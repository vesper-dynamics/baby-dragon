"""Exercise actual supervisor entry point, owned panel and real Files in a virtual session."""
import json
import os
from pathlib import Path
import signal
import select
import socket
import subprocess
import tempfile
import time
import sys

from session.protocol import send, read_message
from session.panel_smoke import write_fixture, verify_dock, verify_default_panel
from session.workspace_smoke import control_credentials, exercise_workspaces

ROOT = Path(__file__).resolve().parents[1]
assert os.getuid() == 0
assert subprocess.check_output(["stat", "-f", "-c", "%T", "/tmp"], text=True).strip() == "tmpfs"
assert not Path("/tmp/.X0-lock").exists()


def until(fn, timeout=15):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            result = fn()
            if result:
                return result
        except (OSError, ValueError, KeyError, AssertionError):
            pass
        time.sleep(.08)
    raise RuntimeError("private session condition timed out")


def descendants(pid):
    children = Path(f"/proc/{pid}/task/{pid}/children").read_text().split()
    for child in children:
        child = int(child)
        yield child
        yield from descendants(child)


def environment(pid):
    return dict(x.split(b"=", 1) for x in Path(f"/proc/{pid}/environ").read_bytes().split(b"\0") if b"=" in x)


def credentials(session):
    for pid in descendants(session.pid):
        try:
            env = environment(pid)
            if b"BD_SESSION_COOKIE" in env and b"BD_SESSION_SOCKET" in env:
                exe = Path(f"/proc/{pid}/exe").readlink()
                if exe.name == "bd-compositor":
                    return env[b"BD_SESSION_SOCKET"].decode(), env[b"BD_SESSION_COOKIE"].decode(), pid
        except OSError:
            pass
    return None


def query(address, cookie, action, **fields):
    with socket.socket(socket.AF_UNIX) as conn:
        conn.settimeout(2)
        conn.connect(address)
        send(conn, {"action": action, "cookie": cookie, **fields})
        return read_message(conn)


def windows(session, expected):
    for pid in descendants(session.pid):
        try:
            env = environment(pid)
            if b"BD_CONTROL_SOCKET" not in env or b"BD_CONTROL_TOKEN" not in env:
                continue
            with socket.socket(socket.AF_UNIX) as conn:
                conn.settimeout(.5)
                conn.connect(env[b"BD_CONTROL_SOCKET"].decode())
                send(conn, {"version":1, "token":env[b"BD_CONTROL_TOKEN"].decode(), "action":{"kind":"snapshot"}})
                result=read_message(conn)
                if result.get("ok") and result.get("mapped_layers",0)>0 and len(result.get("windows",[]))==expected:
                    return True
        except (ValueError,OSError):
            pass
    return False


def exact_stop(pid):
    fd=os.pidfd_open(pid)
    try:
        signal.pidfd_send_signal(fd,signal.SIGKILL)
    finally:
        os.close(fd)


def cleanup(process):
    if process is not None and process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=2)


with tempfile.TemporaryDirectory(prefix="bd-session-smoke.") as directory:
    tmp=Path(directory)
    for name in ("home","run","config","data","cache","state"):
        (tmp/name).mkdir(mode=0o700)
    (tmp/"home/example.txt").write_text("Synthetic fixture only\n")
    env=os.environ.copy()
    env.update({"HOME":str(tmp/"home"),"USER":"fixture","XDG_RUNTIME_DIR":str(tmp/"run"),
                "XDG_CONFIG_HOME":str(tmp/"config"),"XDG_DATA_HOME":str(tmp/"data"),"XDG_CACHE_HOME":str(tmp/"cache"),
                "DBUS_SYSTEM_BUS_ADDRESS":"unix:path="+str(tmp/"no-system-bus")})
    state=tmp/"state/session.json"
    host=unrelated=session=None
    logs=[]
    try:
        hostlog=(tmp/"host.log").open("w+")
        logs.append(hostlog)
        host=subprocess.Popen(["kwin_wayland","--virtual","--no-lockscreen","--no-global-shortcuts",
                               "--no-kactivities","--socket","bd-host","--width","1280","--height","800"],
                              env=env,stdout=hostlog,stderr=subprocess.STDOUT)
        until(lambda:(tmp/"run/bd-host").is_socket())
        env["WAYLAND_DISPLAY"]="bd-host"
        unrelated=subprocess.Popen(["/usr/bin/sleep","90"],env=env)

        def start(label,*restore):
            log=(tmp/(label+".log")).open("w+")
            logs.append(log)
            proc=subprocess.Popen([ROOT/"scripts/session-desktop","--state",str(state),*restore],
                                  env=env,stdout=log,stderr=subprocess.STDOUT)
            return proc

        def ready(proc):
            addr,cookie,comp=until(lambda:credentials(proc))
            result=until(lambda:(r if (r:=query(addr,cookie,"status")).get("ready") else None))
            return addr,cookie,comp,result

        session=start("first")
        address,cookie,comp,status=ready(session)
        assert status["apps"]==[] and status["panel_restarts"]==0
        stage=Path(address).parent/"stage/bin"
        child_env=env|{"BD_SESSION_SOCKET":address,"BD_SESSION_COOKIE":cookie}
        subprocess.run([stage/"bd-files"],env=child_env,check=True)
        running=until(lambda:(r if (r:=query(address,cookie,"status"))["apps"]==["bd-files"] else None))
        assert until(lambda:windows(session,1))
        app_pid=running["app_processes"][0]["pid"]
        panel_pid=running["panel_pid"]
        exact_stop(panel_pid)
        restarted=until(lambda:(r if (r:=query(address,cookie,"status"))["ready"] and r["panel_restarts"]==1 else None))
        assert restarted["panel_pid"]!=panel_pid
        assert restarted["app_processes"][0]["pid"]==app_pid
        print("PASS actual managed Files window and one panel crash restart without restarting the app",flush=True)
        assert query(address,cookie,"logout")["ok"]
        assert session.wait(timeout=15)==0
        session=None
        assert not Path(f"/proc/{app_pid}").exists()
        assert unrelated.poll() is None
        record=json.loads(state.read_text())
        assert record=={"version":1,"apps":["bd-files"],"status":"clean"}
        before=state.read_bytes()
        subprocess.run([ROOT/"scripts/session-desktop","--state",str(state),"--list-restore"],env=env,check=True)
        assert state.read_bytes()==before
        session=start("second")
        address,cookie,comp,status=ready(session)
        assert status["apps"]==[] and status["restore_candidates"]==["bd-files"]
        assert not query(address,cookie,"restore",app="bd-chat")["ok"]
        assert query(address,cookie,"restore",app="bd-files")["ok"]
        until(lambda:windows(session,1))
        status=query(address,cookie,"status")
        app_pid=status["app_processes"][0]["pid"]
        exact_stop(comp)
        assert session.wait(timeout=15)!=0
        session=None
        assert not Path(f"/proc/{app_pid}").exists()
        assert unrelated.poll() is None
        assert json.loads(state.read_text())=={"version":1,"apps":["bd-files"],"status":"crashed"}, state.read_text()
        print("PASS no implicit restoration, explicit tracked restore, and compositor crash checkpoint/reap",flush=True)
        profile=tmp/"input.json"
        profile.write_text(json.dumps({"version":1,"keyboard":{"layouts":["us"],"variants":[],"options":[],"repeat_rate":25,"repeat_delay_ms":200}}))
        session=start("third","--restore","bd-files","--scale","1.25","--input-profile",str(profile))
        address,cookie,comp,status=ready(session)
        until(lambda:windows(session,1))
        assert query(address,cookie,"status")["apps"]==["bd-files"]
        assert query(address,cookie,"logout")["ok"]
        assert session.wait(timeout=15)==0
        session=None
        assert unrelated.poll() is None
        print("PASS reviewed startup restore, explicit scale/input-profile and logout; unrelated process left running",flush=True)
        if all(p.is_file() for p in (ROOT.parent/"bd-portal/target/debug/xdg-desktop-portal-babydragon",
                                    Path("/usr/lib/xdg-desktop-portal"),Path("/usr/lib/xdg-permission-store"),Path("/usr/bin/gdbus"))):
            session=start("portal","--portal","--restore","bd-files")
            address,cookie,comp,status=ready(session)
            until(lambda:windows(session,1))
            status=query(address,cookie,"status")
            app_pid=status["app_processes"][0]["pid"]
            panel_children=[os.pidfd_open(pid) for pid in descendants(status["panel_pid"])]
            assert len(panel_children)>=3
            try:
                exact_stop(status["panel_pid"])
                assert session.wait(timeout=20)!=0
                session=None
                # Private portal services and the actual panel must terminate
                # after the private bus/compositor are shut down, not merely
                # disappear from the supervisor's direct-child inventory.
                watcher=select.poll()
                for fd in panel_children: watcher.register(fd,select.POLLIN)
                remaining=set(panel_children)
                deadline=time.monotonic()+5
                while remaining and time.monotonic()<deadline:
                    for fd,event in watcher.poll(200):
                        if event:
                            remaining.discard(fd)
                            watcher.unregister(fd)
                assert not remaining,"private portal helper survived its private session"
            finally:
                for fd in panel_children: os.close(fd)
            assert not Path(f"/proc/{app_pid}").exists()
            assert unrelated.poll() is None
            assert json.loads(state.read_text())=={"version":1,"apps":["bd-files"],"status":"crashed"}
            logs[-1].seek(0)
            assert "Portal shell failed; stopping this private session without restart." in logs[-1].read()
            print("PASS optional portal shell hard-crash stops the private session without duplicate service restart",flush=True)
        else:
            print("SKIP optional portal shell crash (private portal dependencies unavailable)",flush=True)
        if Path("/usr/bin/gio").is_file() and Path("/usr/bin/update-desktop-database").is_file():
            session=start("mime-editor")
            address,cookie,comp,status=ready(session)
            assert status["apps"]==[]
            assert query(address,cookie,"launch",app="bd-files",args=[])["ok"]
            until(lambda:windows(session,1))
            status=query(address,cookie,"status")
            files_pid=status["app_processes"][0]["pid"]
            # Read only the synthetic fixture app environment: its actual private
            # session capability, XDG stage and PATH are the user's launch route.
            app_env={k.decode():v.decode() for k,v in environment(files_pid).items()}
            resolved=subprocess.check_output(["gio","mime","text/plain"],env=app_env,text=True)
            assert "Default application" in resolved and "org.babydragon.edit.desktop" in resolved
            f=tmp/"home/example.txt";before=f.read_bytes()
            subprocess.run(["gio","open",str(f)],env=app_env,check=True)
            status=until(lambda:(r if (r:=query(address,cookie,"status"))["apps"]==["bd-edit","bd-files"] else None))
            assert until(lambda:windows(session,2))
            assert f.read_bytes()==before
            assert query(address,cookie,"logout")["ok"]
            assert session.wait(timeout=15)==0
            session=None
            assert all(not Path(f"/proc/{x['pid']}").exists() for x in status["app_processes"])
            assert unrelated.poll() is None
            print("PASS private GIO default text open launched actual managed Vesper Edit, fixture unchanged",flush=True)
        session=start("workspace-layout")
        address,cookie,comp,status=ready(session)
        assert status["apps"]==[]
        assert query(address,cookie,"launch",app="bd-files",args=[] )["ok"]
        assert query(address,cookie,"launch",app="bd-edit",args=[str(tmp/"home/example.txt")])["ok"]
        until(lambda:windows(session,2))
        joined=until(lambda:control_credentials(session,descendants,environment))
        exercise_workspaces(joined,until)
        status=query(address,cookie,"status")
        assert query(address,cookie,"logout")["ok"]
        assert session.wait(timeout=15)==0
        session=None
        assert all(not Path(f"/proc/{x['pid']}").exists() for x in status["app_processes"])
        assert unrelated.poll() is None

        # An explicit, already-saved non-reserving dock must not be defeated by
        # development-session fallback flags. Test the exact real layer geometry,
        # not merely the saved JSON or a successful process spawn.
        panel_path=write_fixture(tmp/"config")
        original=panel_path.read_bytes()
        for label, override in (("saved-dock", []), ("temporary-edge", ["--edge", "bottom"])):
            session=start(label,*override)
            address,cookie,comp,status=ready(session)
            joined=until(lambda:control_credentials(session,descendants,environment))
            verify_dock(joined,until,bottom=bool(override))
            assert status["apps"]==[]
            assert query(address,cookie,"launch",app="bd-files",args=[])["ok"]
            until(lambda:windows(session,1))
            status=query(address,cookie,"status")
            assert query(address,cookie,"logout")["ok"]
            assert session.wait(timeout=15)==0
            session=None
            assert panel_path.read_bytes()==original
            assert all(not Path(f"/proc/{x['pid']}").exists() for x in status["app_processes"])
        assert unrelated.poll() is None
        print("PASS real saved center dock, no work-area reservation, temporary edge override and unchanged layout",flush=True)
        malformed=b'{not a valid panel layout'
        panel_path.write_bytes(malformed)
        session=start("invalid-panel")
        address,cookie,comp,status=ready(session)
        joined=until(lambda:control_credentials(session,descendants,environment))
        verify_default_panel(joined,until)
        assert query(address,cookie,"logout")["ok"]
        assert session.wait(timeout=15)==0
        session=None
        assert panel_path.read_bytes()==malformed
        print("PASS malformed layout falls back to reserved bottom panel without rewriting preferences",flush=True)
    except BaseException:
        for log in logs:
            log.seek(0)
            print(log.name, log.read(),file=sys.stderr)
        raise
    finally:
        cleanup(session)
        cleanup(unrelated)
        cleanup(host)
        for log in logs:
            log.close()
