"""Own exact nested session children, monitor startup and recover one crashed panel."""
import hmac
import os
from pathlib import Path
import re
import secrets
import select
import signal
import socket
import stat
import subprocess
import tempfile
import time

from .protocol import private_bus, peer, read_message, send
from .state import APPS, State

MAX_CHILDREN = 16
START_TIMEOUT = 14
PATH_APPS = {"bd-files", "bd-viewer", "bd-notes", "bd-edit", "bd-video", "bd-convert"}


class Child:
    """A Popen child and its exact Linux pidfd. Never signal a reused PID."""
    def __init__(self, argv, env):
        self.proc = subprocess.Popen(argv, env=env)
        self.fd = None
        try:
            self.fd = os.pidfd_open(self.proc.pid)
        except ProcessLookupError:
            self.proc.wait()
        except OSError:
            # Still an unreaped direct child: cannot have reused its PID.
            self.proc.terminate()
            self.proc.wait()
            raise

    @property
    def pid(self):
        return self.proc.pid

    def poll(self):
        return self.proc.poll()

    def stop(self, grace=1.5):
        if self.fd is None:
            return
        try:
            if self.proc.poll() is None:
                try:
                    signal.pidfd_send_signal(self.fd, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    self.proc.wait(timeout=grace)
                except subprocess.TimeoutExpired:
                    try:
                        signal.pidfd_send_signal(self.fd, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    self.proc.wait(timeout=2)
        finally:
            os.close(self.fd)
            self.fd = None

    def close_exited(self):
        if self.fd is not None:
            os.close(self.fd)
            self.fd = None


def parent_pid(pid):
    return int(Path(f"/proc/{pid}/stat").read_text().rsplit(") ", 1)[1].split()[1])


def socket_owned(path, root):
    if path.parent != root:
        return False
    try:
        m = path.lstat()
        return stat.S_ISSOCK(m.st_mode) and m.st_uid == os.getuid()
    except OSError:
        return False


def local_app_args(app, args):
    if not isinstance(args, list):
        raise ValueError("only literal absolute document/folder paths are accepted")
    if app == "bd-edit" and args[:1] == ["--"]:
        args = args[1:]
    limit = 16 if app in {"bd-edit", "bd-convert"} else 1
    if len(args) > limit:
        raise ValueError("too many literal launch paths")
    for arg in args:
        if (app not in PATH_APPS or not isinstance(arg, str) or len(arg.encode()) > 4096
                or not Path(arg).is_absolute() or any(ord(x) < 32 or ord(x) == 127 for x in arg)):
            raise ValueError("application accepts no such launch arguments")
    return args


class Supervisor:
    def __init__(self, scripts, args):
        self.scripts = scripts
        self.root = scripts.parents[1]
        self.args = args
        self.state = None
        self.warning = ""
        self.candidates = set()
        self.comp = None
        self.panel = None
        self.apps = []
        self.exiting_apps = {}
        self.bootstrap = None
        self.control = None
        self.ready = False
        self.restarts = 0
        self.quitting = False
        self.intentional = False
        self.deadline = 0
        self.restored = False
        self.panel_clean_since = None
        self.stage = None
        self.commands = {}
        self.cookie = secrets.token_hex(24)

    def checkpoint(self, status):
        if self.state is None:
            return
        try:
            self.state.checkpoint(self.candidates | {app for app, _ in self.apps}, status)
        except (OSError, ValueError) as exc:
            self.warning = f"Checkpoint disabled: {exc}"
            print(self.warning, flush=True)
            self.state.close()
            self.state = None

    def setup_stage(self, directory):
        self.stage = directory / "stage"
        subprocess.run([self.scripts / "stage-desktop-apps", self.stage], check=True)
        for app in APPS:
            shim = self.stage / "bin" / app
            self.commands[app] = shim.resolve(strict=True)
            expected = self.root / app / "target"
            if not self.commands[app].is_relative_to(expected):
                raise ValueError("staged app outside its sibling checkout")
            shim.unlink()
            shim.symlink_to(self.scripts / "session-client")
        (self.stage / "bin" / "bd-session").symlink_to(self.scripts / "session-client")
        (directory / "catalog").mkdir()
        # A catalog containing managed desktop entries only; application
        # processes themselves retain the user's explicitly configured XDG data.
        env = os.environ.copy()
        env.pop("BD_CONTROL_SOCKET", None)
        env.pop("BD_CONTROL_TOKEN", None)
        env["PATH"] = str(self.stage / "bin") + ":" + env.get("PATH", "/usr/bin:/bin")
        env["BD_SESSION_SOCKET"] = str(directory / "control")
        env["BD_SESSION_COOKIE"] = self.cookie
        env["XDG_CURRENT_DESKTOP"] = "BabyDragon"
        env["XDG_SESSION_DESKTOP"] = "baby-dragon"
        self.app_base = env.copy()
        self.app_base["XDG_DATA_DIRS"] = str(self.stage / "share") + ":" + env.get("XDG_DATA_DIRS", "/usr/local/share:/usr/share")
        self.shell_base = env.copy()
        self.shell_base["XDG_DATA_HOME"] = str(directory / "catalog")
        self.shell_base["XDG_DATA_DIRS"] = str(self.stage / "share")
        if self.args.portal:
            self.app_base["GTK_USE_PORTAL"] = "1"
            self.shell_base["GTK_USE_PORTAL"] = "1"
        self.address = directory / "control"

    def launch_compositor(self):
        comp = self.root / "bd-compositor/target/debug/bd-compositor"
        desktop = self.root / "bd-desktop/target/debug/bd-desktop"
        if not comp.is_file() or not os.access(comp, os.X_OK) or not desktop.is_file() or not os.access(desktop, os.X_OK):
            raise ValueError("build the sibling compositor and desktop before launching")
        self.desktop = desktop
        cmd = [str(comp), "--nested", "--media-keys", "on",
               "--shell-program", str(self.scripts / "session-bootstrap"),
               "--launcher-program", str(desktop), "--launcher-arg", "--launcher",
               "--launcher-arg", "--terminal-program", "--launcher-arg", "foot",
               "--terminal-program", "foot"]
        config = os.environ.get("XDG_CONFIG_HOME")
        root = Path(config) if config and Path(config).is_absolute() else Path(os.environ.get("HOME", "")) / ".config"
        shortcuts = root / "baby-dragon/shortcuts.json"
        if shortcuts.is_absolute() and (shortcuts.exists() or shortcuts.is_symlink()):
            cmd.extend(("--shortcuts", str(shortcuts)))
        if self.args.scale is not None:
            cmd.extend(("--scale", self.args.scale))
        if self.args.input_profile is not None:
            cmd.extend(("--input-profile", str(self.args.input_profile)))
        self.comp = Child(cmd, self.shell_base)
        self.deadline = time.monotonic() + START_TIMEOUT

    def register_shell(self, request, conn, pid):
        if self.control is not None or self.comp.poll() is not None or parent_pid(pid) != self.comp.pid:
            raise ValueError("not the compositor's one-time shell bootstrap")
        if set(request) != {"action", "cookie", "display", "control", "token"}:
            raise ValueError("invalid shell registration")
        display, path, token = request["display"], request["control"], request["token"]
        if (not isinstance(display, str) or not re.fullmatch(r"bd-dragon-(?:[1-9]|[12][0-9]|3[01])", display)
                or not isinstance(path, str) or not re.fullmatch(r"bd-control-[0-9a-f]{16}", Path(path).name)
                or not isinstance(token, str) or not re.fullmatch(r"[0-9a-f]{48}", token)
                or not socket_owned(Path(path), self.runtime) or not socket_owned(self.runtime / display, self.runtime)):
            raise ValueError("invalid nested display capability")
        if stat.S_IMODE(Path(path).lstat().st_mode) != 0o600:
            raise ValueError("nonprivate control socket")
        self.control = path, token
        self.display = display
        self.bootstrap = conn
        self.launch_panel()

    def nested_env(self, shell=False):
        env = self.shell_base.copy() if shell else self.app_base.copy()
        for key in ("DISPLAY", "WAYLAND_SOCKET", "XAUTHORITY", "BD_CONTROL_SOCKET", "BD_CONTROL_TOKEN"):
            env.pop(key, None)
        env["WAYLAND_DISPLAY"] = self.display
        env["XDG_SESSION_TYPE"] = "wayland"
        env["QT_QPA_PLATFORM"] = "wayland"
        env["GDK_BACKEND"] = "wayland"
        if shell:
            env["BD_CONTROL_SOCKET"], env["BD_CONTROL_TOKEN"] = self.control
        else:
            # Apps need only the private address, not the shell capability.
            env.pop("BD_PRIVATE_BUS", None)
        return env

    def launch_panel(self):
        cmd = [str(self.desktop), "--panel", "--panel-default-reserve", "--live-tasks", "--background",
               "--notifications", "--tray", "--panel-default-edge", "bottom",
               "--system-status", "--media-controls", "--terminal-program", "foot"]
        if self.args.edge is not None:
            cmd.extend(("--panel-edge", self.args.edge))
        if self.args.theme != "shared":
            cmd.extend(("--theme", self.args.theme))
        if self.args.portal:
            backend = self.root / "bd-portal/target/debug/xdg-desktop-portal-babydragon"
            if not backend.is_file() or not os.access(backend, os.X_OK):
                raise ValueError("build bd-portal first")
            cmd = [str(self.scripts / "run-private-portal-shell"), str(self.desktop),
                   str(backend), str(self.root / "bd-portal/assets"), *cmd[1:]]
        self.panel = Child(cmd, self.nested_env(shell=True))
        self.panel_started = time.monotonic()
        self.ready = False
        self.deadline = time.monotonic() + START_TIMEOUT

    def check_panel(self):
        if not self.control or not self.panel or self.ready or time.monotonic() - self.panel_started < .25:
            return
        try:
            path, token = self.control
            with socket.socket(socket.AF_UNIX) as conn:
                conn.settimeout(.3)
                conn.connect(path)
                send(conn, {"version": 1, "token": token, "action": {"kind": "snapshot"}})
                state = read_message(conn)
            # A non-reserving dock is also a real panel. Wallpaper/toasts alone
            # do not signal readiness; the compositor reports mapped panels.
            if state.get("ok") and state.get("mapped_panels", 0) > 0:
                self.ready = True
                print("Baby Dragon supervised session ready.", flush=True)
                if not self.restored:
                    self.restored = True
                    for app in self.args.restore:
                        try:
                            self.launch(app, [], restore=True)
                        except (OSError, ValueError) as exc:
                            self.warning = f"Restore {app} failed: {exc}"
                            print(self.warning, flush=True)
        except (OSError, ValueError):
            pass

    def launch(self, app, args, restore=False):
        if (not self.ready or self.quitting or not self.comp or self.comp.poll() is not None
                or not self.panel or self.panel.poll() is not None):
            raise ValueError("session not ready")
        if not isinstance(app, str) or app not in APPS or app not in self.commands:
            raise ValueError("unknown managed app")
        args = local_app_args(app, args)
        if restore:
            if app not in self.candidates or args or any(name == app for name, _ in self.apps):
                raise ValueError("restore requires an exact recorded inactive app ID")
        if len(self.apps) >= MAX_CHILDREN or sum(name == app for name, _ in self.apps) >= 4:
            raise ValueError("managed app process limit")
        child = Child([str(self.commands[app]), *args], self.nested_env())
        if child.poll() is not None:
            child.close_exited()
            raise ValueError("application exited before startup completed")
        self.apps.append((app, child))
        self.candidates.discard(app)
        self.checkpoint("running")
        return {"ok": True, "app": app, "pid": child.pid, "warning": self.warning}

    def reap(self):
        changed = False
        active = []
        for app, child in self.apps:
            rc = child.poll()
            if rc is None:
                active.append((app, child))
                continue
            # Wayland clients may report normal closure just before the
            # compositor's crash is observed. Hold the last open-app snapshot
            # briefly; a live compositor then distinguishes ordinary app close.
            first_seen = self.exiting_apps.setdefault(child.pid, time.monotonic())
            if time.monotonic() - first_seen < .35:
                active.append((app, child))
                continue
            self.exiting_apps.pop(child.pid, None)
            changed = True
            child.close_exited()
            if rc != 0:
                self.candidates.add(app)
                print(f"Managed {app} exited with {rc}; explicit restore available.", flush=True)
        self.apps = active
        if changed:
            self.checkpoint("running")

    def request(self, request, conn, pid):
        cookie = request.get("cookie")
        if not isinstance(cookie, str) or not hmac.compare_digest(cookie, self.cookie):
            raise ValueError("invalid session capability")
        action = request.get("action")
        if action == "shell-ready":
            self.register_shell(request, conn, pid)
            return {"ok": True}
        if action == "status" and set(request) == {"action", "cookie"}:
            return {"ok": True, "ready": self.ready, "panel_pid": self.panel.pid if self.panel else None,
                    "apps": sorted({app for app, _ in self.apps}),
                    "app_processes": [{"app":app, "pid":child.pid} for app, child in self.apps],
                    "restore_candidates": sorted(self.candidates),
                    "panel_restarts": self.restarts, "warning": self.warning}
        if action == "launch" and set(request) == {"action", "cookie", "app", "args"}:
            return self.launch(request["app"], request["args"])
        if action == "restore" and set(request) == {"action", "cookie", "app"}:
            return self.launch(request["app"], [], restore=True)
        if action == "logout" and set(request) == {"action", "cookie"}:
            self.intentional = True
            self.quitting = True
            return {"ok": True, "status": "logging out"}
        raise ValueError("unknown session operation")

    def pump(self, listener):
        if not select.select([listener], [], [], .075)[0]:
            return
        conn, _ = listener.accept()
        conn.settimeout(.3)
        try:
            request = read_message(conn)
            result = self.request(request, conn, peer(conn))
            send(conn, result)
        except (OSError, ValueError, KeyError, RuntimeError) as exc:
            try:
                send(conn, {"ok": False, "error": str(exc)[:200]})
            except OSError:
                pass
        finally:
            if conn is not self.bootstrap:
                conn.close()

    def run(self):
        self.runtime = private_bus()
        probe = os.pidfd_open(os.getpid())
        os.close(probe)
        if self.args.state:
            self.state = State(self.args.state)
            self.candidates = self.state.apps.copy()
        if len(set(self.args.restore)) != len(self.args.restore) or not set(self.args.restore) <= self.candidates:
            if self.state:
                self.state.close()
            raise ValueError("restore choices must occur exactly once in the existing checkpoint")
        rc = 1
        status = "crashed"
        old_handlers = {}
        def stop(_signum, _frame):
            self.intentional = True
            self.quitting = True
        for sig in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
            old_handlers[sig] = signal.signal(sig, stop)
        try:
            with tempfile.TemporaryDirectory(prefix="bd-supervisor.", dir=self.runtime) as tmp:
                self.setup_stage(Path(tmp))
                with socket.socket(socket.AF_UNIX) as listener:
                    listener.bind(str(self.address))
                    os.chmod(self.address, 0o600)
                    listener.listen(8)
                    self.launch_compositor()
                    self.checkpoint("running")
                    try:
                        while not self.quitting:
                            result = self.comp.poll()
                            if result is not None:
                                rc = result if result >= 0 else 128 - result
                                status = "clean" if result == 0 else "crashed"
                                break
                            self.pump(listener)
                            result = self.comp.poll()
                            if result is not None:
                                rc = result if result >= 0 else 128 - result
                                status = "clean" if result == 0 else "crashed"
                                break
                            self.reap()
                            if self.panel:
                                code = self.panel.poll()
                                if code is not None:
                                    self.panel.close_exited()
                                    self.panel = None
                                    self.ready = False
                                    if code == 0:
                                        # A disconnected Wayland client can exit cleanly
                                        # when the compositor actually crashed. Give the
                                        # exact compositor child priority over that result.
                                        self.panel_clean_since = time.monotonic()
                                        continue
                                    if self.args.portal:
                                        # The portal wrapper normally reaps its own children,
                                        # but a hard crash may leave private-bus owners alive.
                                        # Do not relaunch duplicate service owners in that bus.
                                        print("Portal shell failed; stopping this private session without restart.", flush=True)
                                        break
                                    if self.restarts >= 1:
                                        print("Panel failed again; stopping this session.", flush=True)
                                        break
                                    self.restarts += 1
                                    print("Panel crashed; one supervised restart.", flush=True)
                                    self.launch_panel()
                            if self.panel_clean_since is not None:
                                if time.monotonic() - self.panel_clean_since >= .35:
                                    self.intentional = True
                                    break
                                continue
                            self.check_panel()
                            if not self.ready and time.monotonic() > self.deadline:
                                print("Nested session startup timed out.", flush=True)
                                break
                        if self.intentional:
                            rc, status = 0, "clean"
                    finally:
                        # Preserve the open app IDs before ending our owned children.
                        self.checkpoint(status)
                        self.cleanup()
        finally:
            for sig, handler in old_handlers.items():
                signal.signal(sig, handler)
            if self.state:
                self.state.close()
        return rc

    def cleanup(self):
        failures = []
        for child in [*(child for _, child in self.apps), self.panel]:
            if child is not None:
                try:
                    child.stop(grace=5 if child is self.panel and self.args.portal else 1.5)
                except (OSError, subprocess.TimeoutExpired) as exc:
                    failures.append(str(exc))
        if self.bootstrap:
            self.bootstrap.close()
        if self.comp:
            try:
                self.comp.stop()
            except (OSError, subprocess.TimeoutExpired) as exc:
                failures.append(str(exc))
        if failures:
            raise RuntimeError("Some owned processes could not be reaped: " + "; ".join(failures))
