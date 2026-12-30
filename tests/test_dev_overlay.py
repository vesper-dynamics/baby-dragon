"""Local ELF deployment never truncates a mapped executable or package path."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

HOME = Path(__file__).resolve().parents[1]


@unittest.skipUnless(shutil.which("cc"), "C compiler for a tiny synthetic ELF")
class DevelopmentOverlay(unittest.TestCase):
    def test_atomic_replacement_and_rollback(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "worktree"
            map_dir = root / "baby-dragon"
            scripts = map_dir / "scripts"
            scripts.mkdir(parents=True)
            tool = scripts / "bd-dev"
            shutil.copy2(HOME / "scripts/bd-dev", tool)
            paths = []
            for version in (1, 2):
                source = root / f"v{version}.c"
                source.write_text(f'''
#include <stdio.h>
int main(int argc, char **argv) {{
    (void)argv;
    if (argc > 1) getchar();
    puts("version {version}");
    return 0;
}}
''')
                binary = root / f"v{version}"
                subprocess.run(["cc", str(source), "-o", str(binary)], check=True)
                paths.append(binary)
            subprocess.run([tool, "stage", "bd-edit", paths[0]], check=True, capture_output=True)
            exe = map_dir / "target/dev-session/bin/bd-edit"
            previous = exe.stat().st_ino
            old = subprocess.Popen([exe, "wait"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
            try:
                subprocess.run([tool, "stage", "bd-edit", paths[1]], check=True, capture_output=True)
                self.assertNotEqual(previous, exe.stat().st_ino)
                self.assertEqual(subprocess.check_output([exe]), b"version 2\n")
                self.assertEqual(old.communicate(input=b"\n", timeout=3)[0], b"version 1\n")
            finally:
                if old.poll() is None:
                    old.kill()
                    old.wait()
            subprocess.run([tool, "rollback", "bd-edit"], check=True, capture_output=True)
            self.assertEqual(subprocess.check_output([exe]), b"version 1\n")
            # No real session is launched in this test.
            self.assertFalse((map_dir / "target/dev-session/bin/bd-compositor").exists())
            self.assertEqual(subprocess.run([tool, "session"], capture_output=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()
