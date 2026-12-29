"""A disposable ISO profile and exact local-package snapshot; no host install."""
import importlib.machinery
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

HOME = Path(__file__).resolve().parents[1]
LOADER = importlib.machinery.SourceFileLoader("prepare_live", str(HOME / "scripts/prepare-live"))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
LIVE = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(LIVE)
CHECKER = LIVE.load_script("check-arch-packages")


class LiveProfile(unittest.TestCase):
    def test_live_profile_isolated(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            releng = base / "releng"
            for path in ["syslinux/archiso.cfg", "efiboot/loader/entries/01.conf",
                         "airootfs/etc/mkinitcpio.conf.d/archiso.conf",
                         "airootfs/etc/ssh/sshd_config", "airootfs/root/.zlogin"]:
                target = releng / path
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("Arch Linux install medium\n")
            packages = base / "packages"
            packages.mkdir()
            for name in CHECKER.EXPECTED:
                (packages / f"{name}-fixture.pkg.tar.zst").write_bytes(name.encode())
            dest = base / "generated"
            pins = {"fixture": "a" * 40}
            manifest = f"fixture {pins['fixture']}\n".encode()
            with patch.object(LIVE, "load_script", side_effect=lambda n:
                              checker if n == "check-arch-packages" else pin_source):
                from types import SimpleNamespace
                checker = SimpleNamespace(check=lambda _: None, read=lambda *_: manifest)
                pin_source = SimpleNamespace(pins=lambda: pins)
                def repo_add(command, cwd, check):
                    self.assertEqual(command[:2], ["repo-add", "baby-dragon.db.tar.zst"])
                    self.assertEqual(len(command[2:]), len(CHECKER.EXPECTED))
                    self.assertEqual(cwd, dest / "repo")
                    for name in ("baby-dragon.db.tar.zst", "baby-dragon.files.tar.zst"):
                        (cwd / name).write_bytes(b"fixture database")
                    return subprocess.CompletedProcess(command, 0)
                with patch.object(LIVE.subprocess, "run", side_effect=repo_add):
                    LIVE.prepare(packages, dest, releng)
                with self.assertRaisesRegex(ValueError, "new staging directory"):
                    LIVE.prepare(packages, dest, releng)
                checker.read = lambda *_: b"old revision\n"
                with self.assertRaisesRegex(ValueError, "not the current pinned"):
                    LIVE.prepare(packages, base / "stale", releng)
                self.assertFalse((base / "stale").exists())

            profile = dest / "profile"
            root = profile / "airootfs"
            self.assertFalse((root / "root/.zlogin").exists())
            self.assertFalse((root / "etc/ssh").exists())
            self.assertIn("HOOKS=(base udev microcode modconf archiso block filesystems keyboard)",
                          (root / "etc/mkinitcpio.conf.d/archiso.conf").read_text())
            self.assertEqual((root / "etc/systemd/system-generators/systemd-gpt-auto-generator").readlink(), Path("/dev/null"))
            self.assertIn("Vesper Linux live desktop", (profile / "syslinux/archiso.cfg").read_text())
            identity = dict(line.split("=", 1) for line in (root / "etc/os-release").read_text().splitlines())
            self.assertEqual(identity["ID"], "vesper")
            self.assertEqual(identity["ID_LIKE"], "arch")
            self.assertEqual(identity["NAME"], '"Vesper Linux"')
            self.assertEqual(identity["VARIANT_ID"], "development")
            self.assertEqual((root / "etc/hostname").read_text(), "vesper-live\n")
            self.assertIn("Vesper Linux", (root / "etc/motd").read_text())
            self.assertIn('iso_name="vesper-linux"', (profile / "profiledef.sh").read_text())
            self.assertIn("SigLevel = Required DatabaseOptional", (profile / "pacman.conf").read_text())
            self.assertIn(f"Server = file://{dest / 'repo'}", (profile / "pacman.conf").read_text())
            self.assertIn(f"GPGDir = {dest / 'keyring'}", (profile / "pacman.conf").read_text())
            self.assertNotIn("SigLevel = Never", (root / "etc/pacman.conf").read_text())
            self.assertNotIn(str(dest), (root / "etc/pacman.conf").read_text())
            self.assertEqual((dest / "REVISIONS").read_bytes(), manifest)
            selected = {line.strip() for line in (profile / "packages.x86_64").read_text().splitlines()
                        if line.strip() and not line.startswith("#")}
            self.assertTrue(set(CHECKER.EXPECTED) <= selected)
            self.assertTrue({
                "base", "uutils-coreutils", "fd", "ripgrep", "fzf", "zoxide",
                "eza", "bat", "fish", "bash", "zsh", "micro", "git", "rust",
                "rust-src", "rust-analyzer", "gcc", "clang", "gdb", "lldb",
                "make", "cmake", "ninja", "meson", "just", "pkgconf",
                "python", "python-pip", "python-pytest", "uv", "nodejs",
                "npm", "bun", "amd-ucode", "vulkan-radeon", "xorg-xwayland",
                "vulkan-intel", "vulkan-virtio",
            } <= selected)
            self.assertTrue({"nano", "vi", "vim", "neovim", "emacs", "nvidia"}.isdisjoint(selected))
            self.assertTrue((root / "etc/skel/.bashrc").is_file())
            self.assertTrue((root / "etc/skel/.zshrc").is_file())
            self.assertTrue((root / "etc/skel/.config/fish/config.fish").is_file())
            self.assertTrue({"openssh", "sudo", "cloud-init", "archinstall", "udisks2"}.isdisjoint(selected))
            self.assertIn("root:!", (root / "etc/shadow").read_text())
            self.assertIn("dragon:!", (root / "etc/shadow").read_text())
            for vt in (1, 2):
                self.assertIn("--autologin dragon", (root / f"etc/systemd/system/getty@tty{vt}.service.d/autologin.conf").read_text())
            profile_text = (root / "etc/skel/.bash_profile").read_text()
            self.assertIn("/dev/tty1", profile_text)
            self.assertNotIn("exec ", profile_text)
            self.assertNotIn("while ", profile_text)
            # The real live entry point refuses non-live execution before calling the compositor.
            result = subprocess.run([root / "usr/local/bin/baby-dragon-live"], stdin=subprocess.DEVNULL,
                                    capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn(b"only for the live image", result.stderr)
            subprocess.run(["sha256sum", "--strict", "-c", "SHA256SUMS"], cwd=dest / "repo",
                           check=True, capture_output=True)

    def test_profile_shell_syntax(self):
        for script in (HOME / "scripts/build-live", HOME / "packaging/live/profiledef.sh",
                       HOME / "packaging/live/airootfs/usr/local/bin/baby-dragon-live",
                       HOME / "packaging/live/airootfs/etc/skel/.bash_profile"):
            subprocess.run(["bash", "-n", script], check=True)


if __name__ == "__main__":
    unittest.main()
