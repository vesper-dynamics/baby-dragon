"""Synthetic session state, path and process ownership checks."""
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from session.state import State, inspect, validate
from session.supervisor import Child, local_app_args


class SessionTests(unittest.TestCase):
    def test_checkpoint_is_explicit_bounded_and_atomic(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "checkpoint.json"
            self.assertEqual(inspect(path), (set(), "clean"))
            self.assertFalse(path.exists())
            state = State(path)
            try:
                self.assertFalse(path.exists())
                state.checkpoint({"bd-notes"}, "running")
                self.assertEqual(inspect(path), ({"bd-notes"}, "running"))
                self.assertEqual(path.stat().st_mode & 0o777, 0o600)
                with self.assertRaises((OSError, ValueError)):
                    State(path)
                state.checkpoint({"bd-notes", "bd-files"}, "crashed")
                payload = json.loads(path.read_text())
                self.assertEqual(payload["apps"], ["bd-files", "bd-notes"])
                self.assertNotIn("path", payload)
                path.write_text(json.dumps({"version":1,"apps":["bd-monitor"],"status":"clean"}))
                with self.assertRaises(ValueError):
                    state.checkpoint({"bd-files"}, "clean")
                self.assertEqual(inspect(path), ({"bd-monitor"}, "clean"))
            finally:
                state.close()

    def test_checkpoint_rejects_untrusted_content_and_paths(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "data"
            for invalid in (
                    {"version":1,"apps":["/bin/sh"],"status":"clean"},
                    {"version":1,"apps":["bd-files","bd-files"],"status":"clean"},
                    {"version":1,"apps":["bd-notes"],"status":"clean","argv":["x"]},
                    {"version":2,"apps":[],"status":"running"}):
                with self.assertRaises(ValueError):
                    validate(invalid)
            path.write_bytes(b"x"*8193)
            path.chmod(0o600)
            with self.assertRaises(ValueError):
                inspect(path)
            alias = root / "link"
            alias.symlink_to(path)
            with self.assertRaises(OSError):
                inspect(alias)
            path.write_text(json.dumps({"version":1,"apps":[],"status":"clean"}))
            path.chmod(0o644)
            with self.assertRaises(ValueError):
                inspect(path)

    def test_app_arguments_do_not_allow_commands(self):
        self.assertEqual(local_app_args("bd-files", ["/fixture with spaces"]), ["/fixture with spaces"])
        self.assertEqual(local_app_args("bd-convert", ["/one.flac", "/two.flac"]), ["/one.flac", "/two.flac"])
        self.assertEqual(local_app_args("bd-video", ["/movie with spaces.mkv"]), ["/movie with spaces.mkv"])
        self.assertEqual(local_app_args("bd-edit", ["--", "/one.rs", "/second file"]), ["/one.rs", "/second file"])
        for app, args in (("bd-files", ["--anything"]), ("bd-monitor", ["/fixture"]),
                          ("bd-viewer", ["/fixture", "extra"]), ("bd-video", ["/a.mp4", "/b.mp4"]), ("bd-video", ["--helper"]), ("bd-convert", ["--apply"]), ("bd-convert", ["/x"]*17), ("bd-notes", ["x"]), ("bd-edit", ["--", "--help"]), ("bd-edit", ["/x"]*17)):
            with self.assertRaises(ValueError):
                local_app_args(app, args)

    @unittest.skipUnless(hasattr(os, "pidfd_open") and hasattr(signal, "pidfd_send_signal"),
                         "requires Linux pidfd")
    def test_only_exact_owned_child_is_stopped(self):
        unrelated = subprocess.Popen(["/usr/bin/sleep", "20"])
        child = Child(["/usr/bin/sleep", "20"], os.environ.copy())
        try:
            self.assertIsNone(child.poll())
            child.stop()
            self.assertIsNotNone(child.poll())
            self.assertIsNone(unrelated.poll())
        finally:
            child.stop()
            unrelated.terminate()
            unrelated.wait(timeout=2)
