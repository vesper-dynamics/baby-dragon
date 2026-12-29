"""Exercise disposable interactive startup without touching user configuration."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SKEL = Path(__file__).resolve().parents[1] / "packaging/live/airootfs/etc/skel"
SHELLS = {
    "bash": (["--noprofile", "--norc"], ".bashrc"),
    "zsh": (["-f"], ".zshrc"),
    "fish": (["--no-config"], ".config/fish/config.fish"),
}


class LiveShells(unittest.TestCase):
    def test_interactive_aliases_and_noninteractive_compatibility(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            (home / "bin").mkdir()
            tool = home / "bin/uu-ls"
            tool.write_text("#!/bin/sh\nprintf '%s\\n' vesper-uutils-fixture\n")
            tool.chmod(0o755)
            (home / "fixture-file").touch()
            env = {
                "HOME": str(home), "ZDOTDIR": str(home),
                "XDG_CONFIG_HOME": str(home / ".config"),
                "XDG_DATA_HOME": str(home / ".local/share"),
                "XDG_CACHE_HOME": str(home / ".cache"),
                "PATH": f"{home / 'bin'}:/usr/bin:/bin",
                "TERM": "xterm-256color", "EDITOR": "custom-editor",
                "LC_ALL": "C",
            }
            for shell, (flags, config) in SHELLS.items():
                with self.subTest(shell=shell):
                    path = shutil.which(shell)
                    if path is None:
                        continue
                    config_path = SKEL / config
                    source = f'source "{config_path}"\n'
                    syntax = subprocess.run(
                        [path, *flags, "-n", str(config_path)],
                        env=env, cwd=home, capture_output=True,
                    )
                    self.assertEqual(syntax.returncode, 0, syntax.stderr.decode())
                    # Explicit commands must still invoke the compatibility tool.
                    interactive = subprocess.run(
                        [path, *flags, "-i", "-c", source +
                         'eval ls; command ls fixture-file; printf "%s\\n" "$EDITOR" "$VISUAL"'],
                        env=env, cwd=home, capture_output=True, text=True, timeout=20,
                    )
                    self.assertEqual(interactive.returncode, 0, interactive.stderr)
                    self.assertEqual(interactive.stdout.splitlines(),
                                     ["vesper-uutils-fixture", "fixture-file",
                                      "custom-editor", "micro"])
                    script = subprocess.run(
                        [path, *flags, "-c", source + "ls fixture-file"],
                        env=env, cwd=home, capture_output=True, text=True, timeout=20,
                    )
                    self.assertEqual(script.returncode, 0, script.stderr)
                    self.assertEqual(script.stdout.strip(), "fixture-file")
