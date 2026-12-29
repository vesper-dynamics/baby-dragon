"""Package source identity and staging, without system installation."""
import configparser
import importlib.machinery
import importlib.util
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest

HOME = Path(__file__).resolve().parents[1]
ROOT = HOME.parent
LOADER = importlib.machinery.SourceFileLoader("package_arch", str(HOME / "scripts/package-arch"))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
MODULE = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(MODULE)


class ArchPackage(unittest.TestCase):
    def test_source_archive_uses_commit_not_working_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            repo = directory / "fixture"
            repo.mkdir()
            def git(*args):
                return subprocess.check_output(["git", "-C", str(repo), *args])
            git("init", "-q")
            (repo / "tracked").write_text("pinned")
            git("add", "tracked")
            git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                "commit", "-qm", "Fixture")
            pin = git("rev-parse", "HEAD").decode().strip()
            (repo / "tracked").write_text("uncommitted")
            (repo / "not-in-source").write_text("untracked")
            old_root = MODULE.ROOT
            try:
                MODULE.ROOT = directory
                first, second = directory / "first.tar.gz", directory / "second.tar.gz"
                for path in (first, second):
                    MODULE.archive_sources(path, {"fixture": pin}, 1234)
                self.assertEqual(first.read_bytes(), second.read_bytes())
                with tarfile.open(first) as archive:
                    self.assertEqual(archive.extractfile("source/fixture/tracked").read(), b"pinned")
                    self.assertNotIn("source/fixture/not-in-source", archive.getnames())
                    self.assertEqual(archive.extractfile("source/REVISIONS").read(),
                                     f"fixture {pin}\n".encode())
            finally:
                MODULE.ROOT = old_root

    def test_split_staging_owns_only_its_files(self):
        packages = ("baby-dragon-session", "bd-compositor", "bd-desktop", "weft",
                    "synweft", "spool", "bd-player", "bd-mp3diags", "bd-files", "bd-monitor", "bd-viewer", "bd-settings", "bd-notes", "bd-edit", "bd-video", "bd-convert", "bd-fetch")
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            source = directory / "source"
            source.mkdir()
            (source / "REVISIONS").write_text("fixture\n")
            for package in packages:
                repo = "baby-dragon" if package == "baby-dragon-session" else package
                (source / repo).symlink_to(ROOT / repo, target_is_directory=True)
            target = directory / "target/release"
            target.mkdir(parents=True)
            notices = directory / "notices"
            notices.mkdir()
            for repo in packages[1:]:
                (notices / f"{repo}.txt").write_text("fixture")
            for command in (*packages[1:-1], "bd-mp3diags-cli", "bdfetch"):
                binary = target / command
                binary.write_text("#!/bin/sh\nexit 0\n")
                binary.chmod(0o755)
            paths = set()
            for package in packages:
                stage = directory / "stage" / package
                subprocess.run(
                    ["bash", "-c", 'set -e; source "$1"; pkgname=$2; srcdir=$3; pkgdir=$4; "package_$pkgname"',
                     "fixture", str(HOME / "packaging/arch/PKGBUILD.in"), package,
                     str(directory), str(stage)],
                    check=True, capture_output=True,
                )
                files = {p.relative_to(stage) for p in stage.rglob("*") if p.is_file()}
                self.assertTrue(files)
                self.assertTrue(paths.isdisjoint(files), package)
                self.assertTrue(all(str(p).startswith("usr/") for p in files))
                self.assertIn(Path(f"usr/share/licenses/{package}/LICENSE"), files)
                if package == "bd-desktop":
                    self.assertIn(Path("usr/share/applications/org.babydragon.activity.desktop"), files)
                    self.assertIn(Path("usr/share/icons/hicolor/scalable/apps/org.babydragon.activity.svg"), files)
                if package == "bd-settings":
                    bundle = Path("usr/share/baby-dragon/bundles/vesper-dusk")
                    for name in ("appearance.json", "wallpaper.png", "README.md"):
                        self.assertIn(bundle / name, files)
                        original = ROOT / "bd-settings/assets/bundles/vesper-dusk" / name
                        self.assertEqual((stage / bundle / name).read_bytes(), original.read_bytes())
                paths.update(files)
                for desktop in stage.glob("usr/share/applications/*.desktop"):
                    config = configparser.ConfigParser(interpolation=None)
                    config.read(desktop)
                    entry = config["Desktop Entry"]
                    command = entry["Exec"].split()[0]
                    self.assertTrue((stage / "usr/bin" / command).is_file())
                    self.assertTrue(list(stage.glob(f"usr/share/icons/hicolor/*/apps/{entry['Icon']}.*")))
            self.assertIn(Path("usr/bin/baby-dragon-session"), paths)
            self.assertIn(Path("usr/bin/bd-mp3diags-cli"), paths)
            self.assertIn(Path("usr/bin/bdfetch"), paths)
            self.assertIn(Path("usr/share/licenses/bd-fetch/LICENSE-fastfetch.txt"), paths)
            self.assertFalse(any("wayland-sessions" in str(path) for path in paths))

    def test_non_tty_is_refused_without_launching(self):
        result = subprocess.run([HOME / "scripts/native-desktop", "--run", "--xwayland", "on"],
                                stdin=subprocess.DEVNULL, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn(b"spare foreground text VT", result.stderr)


if __name__ == "__main__":
    unittest.main()
