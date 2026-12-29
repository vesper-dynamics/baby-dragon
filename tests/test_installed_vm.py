"""Installed VM gate tested with a disposable raw file and synthetic QEMU process."""
from contextlib import redirect_stdout
import importlib.machinery
import importlib.util
import io
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

HOME = Path(__file__).resolve().parents[1]
LOADER = importlib.machinery.SourceFileLoader("installed_vm", str(HOME / "scripts/smoke-installed-vm"))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
VM = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(VM)


class InstalledVM(unittest.TestCase):
    def test_virtual_boot_args_and_source_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            disk = root / "fixture.img"
            with disk.open("xb") as file:
                file.truncate(VM.MIN_DISK)
                file.seek(512)
                file.write(b"EFI PART")
                file.seek(VM.MIN_DISK - 5)
                file.write(b"tail!")
            code, variables = root / "code.fd", root / "vars.fd"
            code.write_bytes(b"immutable-code")
            variables.write_bytes(b"immutable-vars")
            qemu = root / "mock-qemu"
            qemu.write_text("""#!/usr/bin/env python3
import json,os,pathlib,sys,time
args=sys.argv[1:]
assert args[args.index('-nic')+1]=='none'
assert args[args.index('-display')+1]=='none'
assert args[args.index('-machine')+1]=='q35,accel=tcg'
assert '-nodefaults' in args and '-no-user-config' in args
assert not any(x in args for x in ('-hda','-cdrom','-usbdevice','-virtfs','-netdev'))
block=json.loads(args[args.index('-blockdev')+1])
disk=pathlib.Path(block['file']['filename'])
assert disk.name=='guest.img' and disk.is_file()
with disk.open('r+b') as f:
    f.seek(512)
    assert f.read(8)==b'EFI PART'
    f.seek(0)
    f.write(b'guest change')
drives=[args[i+1] for i,a in enumerate(args) if a=='-drive']
assert len(drives)==2 and 'readonly=on' in drives[0]
pathlib.Path(drives[1].split('file=')[1]).write_bytes(b'guest changed vars')
request=args[args.index('-fw_cfg')+1].split('string=')[1]
serial=pathlib.Path(args[args.index('-serial')+1].removeprefix('file:'))
serial.write_text('VESPER_INSTALLED_READY:'+request+'\\n')
pathlib.Path(sys.argv[0]+'.pid').write_text(str(os.getpid()))
time.sleep(30)
""")
            qemu.chmod(0o700)
            before = disk.stat()
            for mode in VM.MODES:
                output = io.StringIO()
                with redirect_stdout(output):
                    VM.boot(disk, code, variables, mode, 3, str(qemu))
                self.assertIn(f"guest readiness ({mode})", output.getvalue())
                pid = int((root / "mock-qemu.pid").read_text())
                self.assertFalse(Path(f"/proc/{pid}").exists(), "disposable guest survived")
            with disk.open("rb") as file:
                self.assertEqual(file.read(12), b"\0"*12)
                file.seek(512)
                self.assertEqual(file.read(8), b"EFI PART")
                file.seek(-5, os.SEEK_END)
                self.assertEqual(file.read(), b"tail!")
            self.assertEqual(disk.stat().st_mtime_ns, before.st_mtime_ns)
            self.assertEqual(code.read_bytes(), b"immutable-code")
            self.assertEqual(variables.read_bytes(), b"immutable-vars")
            # A mock guest process exit or a stale marker is not boot evidence.
            qemu.write_text("#!/bin/sh\nexit 0\n")
            with self.assertRaisesRegex(ValueError, "no boot acceptance"):
                VM.boot(disk, code, variables, "full", 3, str(qemu))

    def test_nonregular_symlink_and_non_gpt_refused(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            file = root / "raw.img"
            with file.open("xb") as stream:
                stream.truncate(VM.MIN_DISK)
            alias, fifo, destination = root/"alias.img", root/"fifo", root/"out.img"
            alias.symlink_to(file)
            os.mkfifo(fifo)
            for rejected in (alias, fifo, root):
                with self.assertRaises(ValueError):
                    VM.copy_regular(rejected, destination, 1, VM.MAX_DISK)
                self.assertFalse(destination.exists())
            with self.assertRaisesRegex(ValueError, "GPT"):
                VM.copy_regular(file, destination, VM.MIN_DISK, VM.MAX_DISK, gpt=True)
            self.assertFalse(destination.exists())

    def test_guest_reporter_syntax(self):
        subprocess.run(["sh", "-n", HOME/"packaging/installer-smoke/guest-ready"], check=True)


if __name__ == "__main__":
    unittest.main()
