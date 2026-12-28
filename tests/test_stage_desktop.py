"""Staging never installs applications or touches host XDG roots."""
import importlib.machinery
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

HOME = Path(__file__).resolve().parents[1]
LOADER = importlib.machinery.SourceFileLoader("stage_apps", str(HOME / "scripts/stage-desktop-apps"))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
STAGE = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(STAGE)


class StageDesktop(unittest.TestCase):
    def test_new_stage_preserves_originals(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            apps = {"bd-files": "org.babydragon.files"}
            for repo, cmd in (("bd-files", "bd-files"), ("spool", "spool"),
                              ("bd-mp3diags", "bd-mp3diags-cli"), ("bd-fetch", "bdfetch")):
                binary = root / repo / "target/debug" / cmd
                binary.parent.mkdir(parents=True)
                binary.write_text("#!/bin/sh\nexit 0\n")
                binary.chmod(0o755)
            assets = root / "bd-files/assets"
            icon = assets / "icons/hicolor/scalable/apps/org.babydragon.files.svg"
            icon.parent.mkdir(parents=True)
            icon.write_text("<svg/>")
            entry = assets / "org.babydragon.files.desktop"
            entry.write_text("[Desktop Entry]\nExec=bd-files %f\nTryExec=bd-files\nIcon=org.babydragon.files\n")
            with patch.object(STAGE, "ROOT", root), patch.object(STAGE, "APPS", apps):
                stage = root / "stage"
                STAGE.prepare(stage)
                self.assertEqual((stage / "share/applications" / entry.name).read_bytes(), entry.read_bytes())
                self.assertTrue((stage / "bin/bd-files").is_symlink())
                self.assertEqual((stage / "bin/bd-files").resolve(), root / "bd-files/target/debug/bd-files")
                with self.assertRaises(FileExistsError):
                    STAGE.prepare(stage)
                entry.write_text("[Desktop Entry]\nExec=another-command\nIcon=org.babydragon.files\n")
                with self.assertRaisesRegex(ValueError, "Unexpected desktop command"):
                    STAGE.prepare(root / "bad")
                self.assertFalse((root / "bad").exists())


if __name__ == "__main__":
    unittest.main()
