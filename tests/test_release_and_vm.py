"""Deterministic archive and disposable guest invocation; no real VM required."""
from contextlib import redirect_stdout
import io
import importlib.machinery
import importlib.util
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest

HOME = Path(__file__).resolve().parents[1]


def load(name):
    loader = importlib.machinery.SourceFileLoader(name.replace("-", "_"), str(HOME / "scripts" / name))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


RELEASE = load("package-release")
VM = load("smoke-live-vm")


class ReleaseAndVM(unittest.TestCase):
    def test_deterministic_archive_regular_members(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            files = {"bin/tool": (0o755, b"ELF fixture"), "share/licenses/fixture/LICENSE": (0o644, b"license")}
            for file in (root / "first.tar.gz", root / "second.tar.gz"):
                RELEASE.archive(file, "fixture-version", files)
            self.assertEqual((root / "first.tar.gz").read_bytes(), (root / "second.tar.gz").read_bytes())
            with tarfile.open(root / "first.tar.gz") as archive:
                for item in archive:
                    self.assertTrue(item.isfile())
                    self.assertTrue(item.name.startswith("fixture-version/"))
                    self.assertEqual(item.uid, 0)
                    self.assertEqual(item.mode, files[item.name.removeprefix("fixture-version/")][0])

    def test_qemu_invocation_and_disposable_ovmf(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            iso = root / "fixture.iso"
            iso.write_bytes(b"\0" * (16 * 2048 + 1) + b"CD001")
            code, variables = root / "code.fd", root / "vars.fd"
            code.write_bytes(b"unchanged-code")
            variables.write_bytes(b"unchanged-vars")
            fixture = root / "mock-qemu"
            fixture.write_text("""#!/usr/bin/env python3
import pathlib,sys
args=sys.argv[1:]
assert args[args.index('-nic')+1]=='none'
assert args[args.index('-display')+1]=='none'
assert args[args.index('-machine')+1]=='q35,accel=tcg'
assert '-no-user-config' in args
assert '-hda' not in args and '-usbdevice' not in args
drives=[args[i+1] for i,arg in enumerate(args) if arg=='-drive']
if drives:
    assert len(drives)==2 and 'readonly=on' in drives[0]
    pathlib.Path(drives[1].split('file=')[1]).write_bytes(b'guest changed vars')
nonce=args[args.index('-fw_cfg')+1].split('string=')[1]
serial=pathlib.Path(args[args.index('-serial')+1].removeprefix('file:'))
serial.write_text('BABY_DRAGON_LIVE_READY:'+nonce+'\\n')
""")
            fixture.chmod(0o755)
            for firmware, vars_file in ((None, None), (code, variables)):
                buffer = io.StringIO()
                with redirect_stdout(buffer):
                    VM.boot(iso, 3, firmware, vars_file, str(fixture))
                self.assertIn("live userspace and local login service ready", buffer.getvalue())
            self.assertEqual(code.read_bytes(), b"unchanged-code")
            self.assertEqual(variables.read_bytes(), b"unchanged-vars")
            with self.assertRaisesRegex(ValueError, "both OVMF"):
                VM.boot(iso, 3, code, None, str(fixture))
            with self.assertRaisesRegex(ValueError, "not an ISO"):
                VM.boot(code, 3, qemu=str(fixture))
            fixture.write_text("#!/bin/sh\nexit 0\n")
            with self.assertRaisesRegex(ValueError, "did not report"):
                VM.boot(iso, 3, qemu=str(fixture))

    def test_marker_script_has_valid_shell(self):
        subprocess.run(["sh", "-n", HOME / "packaging/live/airootfs/usr/local/bin/baby-dragon-smoke-ready"],
                       check=True)


if __name__ == "__main__":
    unittest.main()
