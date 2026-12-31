"""Development wrappers must fail before opening host services on bad input."""
import ast
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

HOME = Path(__file__).resolve().parents[1]


class PlumbingEntrypoints(unittest.TestCase):
    def test_nested_options(self):
        script = HOME / "scripts/nested-desktop"
        help_result = subprocess.run([script, "--help"], capture_output=True, check=True)
        self.assertIn(b"--portal", help_result.stdout)
        self.assertIn(b"--scale FACTOR", help_result.stdout)
        self.assertIn(b"--input-profile", help_result.stdout)
        for options in (["--scale"], ["--scale", "1.25", "--scale", "2"],
                        ["--portal", "--portal"], ["--input-profile"],
                        ["--input-profile", "relative.json"],
                        ["--input-profile", "/one.json", "--input-profile", "/two.json"]):
            result = subprocess.run([script, "shared", "bottom", *options], capture_output=True)
            self.assertEqual(result.returncode, 2)

    def test_native_audio_help_and_headless_guard(self):
        script = HOME / "scripts/run-native-session"
        result = subprocess.run([script, "/no/compositor", "/no/desktop", "/no/bus", "--help"],
                                capture_output=True, check=True)
        self.assertIn(b"--audio-controls on|off (default on", result.stdout)
        result = subprocess.run([script, "/no/compositor", "/no/desktop", "/no/bus"],
                                stdin=subprocess.DEVNULL, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"spare foreground text VT", result.stderr)

    def test_x11_apps_work_unless_turned_off(self):
        """VLC and others start without a window when the session has no X11."""
        with tempfile.TemporaryDirectory() as tmp:
            tools = Path(tmp)
            for name in ("compositor", "desktop", "foot", "Xwayland"):
                (tools / name).write_text("#!/bin/sh\n")
            (tools / "bus").write_text('#!/bin/sh\nprintf "%s\\n" "$@"\n')
            for tool in tools.iterdir():
                tool.chmod(0o755)

            def launch(*options):
                return subprocess.run(
                    ["/bin/sh", HOME / "scripts/run-native-session", tools / "compositor", tools / "desktop",
                     tools / "bus", "--managed-session", "on", *options],
                    env={"PATH": tmp, "HOME": tmp}, capture_output=True, text=True)

            self.assertIn("--xwayland\non\n", launch().stdout)
            self.assertEqual(launch("--xwayland", "on").stdout.count("--xwayland"), 1)
            self.assertNotIn("--xwayland", launch("--xwayland", "off").stdout)
            self.assertEqual(launch("--xwayland", "maybe").returncode, 2)

            # The bridge runs the compositor only when it sits beside it.
            self.assertEqual(launch().stdout.splitlines()[0], str(tools / "compositor"))
            (tools / "bd-bridge").write_text("#!/bin/sh\n")
            (tools / "bd-bridge").chmod(0o755)
            self.assertEqual(launch().stdout.splitlines()[:5],
                             [str(tools / "bd-bridge"), "session", "--", str(tools / "compositor"), "--drm"])
            (tools / "Xwayland").unlink()
            result = launch()
            self.assertEqual((result.returncode, "--xwayland" in result.stdout), (0, False))

    def test_portal_shell_rejects_unmarked_bus(self):
        with tempfile.TemporaryDirectory() as tmp:
            environment = dict(os.environ, XDG_RUNTIME_DIR=tmp, DBUS_SESSION_BUS_ADDRESS="unix:path=/no/host")
            environment.pop("BD_PRIVATE_BUS", None)
            result = subprocess.run([HOME / "scripts/run-private-portal-shell", "/no/desktop",
                                     "/no/backend", "/no/assets"], env=environment, capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn(b"private session bus", result.stderr)

    def test_fixture_source_syntax(self):
        for script in ("run-private-portal-shell", "nested-desktop", "run-native-session"):
            subprocess.run(["sh", "-n", HOME / "scripts" / script], check=True)
        for script in ("keyring-smoke", "portal-frontend-smoke"):
            subprocess.run(["bash", "-n", HOME / "scripts" / script], check=True)
        ast.parse((HOME / "scripts/portal-frontend-check.py").read_text())


if __name__ == "__main__":
    unittest.main()
