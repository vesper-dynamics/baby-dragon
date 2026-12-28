"""Refuse unsafe local package members before any staging or installation."""
import importlib.machinery
import importlib.util
import io
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest

HOME = Path(__file__).resolve().parents[1]
LOADER = importlib.machinery.SourceFileLoader("check_packages", str(HOME / "scripts/check-arch-packages"))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
CHECKER = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(CHECKER)


class Members(unittest.TestCase):
    def package(self, root, entries):
        source = root / "fixture.tar"
        package = root / "fixture.pkg.tar.zst"
        with tarfile.open(source, "w") as archive:
            for entry in entries:
                body = b"fixture"
                if entry.isfile():
                    entry.size = len(body)
                    archive.addfile(entry, io.BytesIO(body))
                else:
                    archive.addfile(entry)
        subprocess.run(["zstd", "-fq", str(source), "-o", str(package)], check=True)
        return package

    def test_regular_files_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            info = tarfile.TarInfo("usr/bin/test")
            self.assertEqual(CHECKER.files_in(self.package(root, [info])), {"usr/bin/test"})
            link = tarfile.TarInfo("usr/bin/link")
            link.type = tarfile.SYMTYPE
            link.linkname = "/outside"
            with self.assertRaisesRegex(ValueError, "member type"):
                CHECKER.files_in(self.package(root, [link]))
            with self.assertRaisesRegex(ValueError, "duplicate"):
                CHECKER.files_in(self.package(root, [info, info]))
            with self.assertRaisesRegex(ValueError, "unsafe|Unsafe"):
                CHECKER.files_in(self.package(root, [tarfile.TarInfo("usr/../outside")]))
            info.mode = 0o4755
            with self.assertRaisesRegex(ValueError, "special permissions"):
                CHECKER.files_in(self.package(root, [info]))


if __name__ == "__main__":
    unittest.main()
