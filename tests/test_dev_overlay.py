"""Live updates switch complete sets and never disturb the running one."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

HOME = Path(__file__).resolve().parents[1]
CORE = ("bd-compositor", "bd-desktop", "bd-settings")
REPOSITORIES = (*CORE, "bd-ember", "bd-bridge", "bd-mcp")


@unittest.skipUnless(shutil.which("cargo"), "Cargo for tiny synthetic programs")
class DevelopmentSets(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        base = Path(temporary.name).resolve()
        self.root, self.data = base / "checkouts", base / "data"
        self.state = self.data / "baby-dragon/dev"
        self.env = {"PATH": os.environ["PATH"], "HOME": os.environ.get("HOME", "/"),
                    "XDG_DATA_HOME": str(self.data), "XDG_CACHE_HOME": str(base / "cache"),
                    "XDG_RUNTIME_DIR": str(base), "GIT_CONFIG_GLOBAL": "/dev/null",
                    **{f"GIT_{who}_{what}": "fixture@example.invalid" for who in ("AUTHOR", "COMMITTER")
                       for what in ("NAME", "EMAIL")}}
        for name in ("CARGO_HOME", "RUSTUP_HOME"):
            if name in os.environ:
                self.env[name] = os.environ[name]
        self.write("bd-gui", "Cargo.toml", '[package]\nname="bd-gui"\nversion="0.1.0"\nedition="2024"\n[workspace]\n')
        self.write("bd-gui", "src/lib.rs", 'pub const LOOK: &str = "one";\n')
        for name in REPOSITORIES:
            self.write(name, "Cargo.toml", f'''[package]
name="{name}"
version="0.1.0"
edition="2024"
[workspace]
[features]
drm=[]
xwayland=[]
[dependencies]
bd-gui={{path="../bd-gui"}}
''')
            self.program(name, "one")
        self.write("bd-bridge", "src/bin/bdctl.rs", 'fn main() { println!("bdctl"); }\n')
        self.write("baby-dragon", "scripts/run-native-session", '#!/bin/sh\nprintf "%s\\n" "$@"\n')
        self.write("baby-dragon", "scripts/private-bus", "#!/bin/sh\n")
        self.write("baby-dragon", "tests/test_plumbing_entrypoints.py",
                   "import unittest\nclass Launcher(unittest.TestCase):\n    def test_it(self): pass\n")
        shutil.copy2(HOME / "scripts/bd-dev", self.root / "baby-dragon/scripts/bd-dev")
        for name in ("bd-gui", *REPOSITORIES, "baby-dragon"):
            self.write(name, "scripts/check", "#!/bin/sh\nexit 0\n")
            if name != "baby-dragon":
                subprocess.run(["cargo", "generate-lockfile", "--offline"], cwd=self.root / name,
                               env=self.env, check=True, capture_output=True)
            self.git(name, "init", "-q")
            self.commit(name)
        self.tool = self.root / "baby-dragon/scripts/bd-dev"
        self.dev("install")
        self.tool = self.state / "bd-dev"

    def write(self, repo, name, text):
        path = self.root / repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        if "scripts" in path.parts:
            path.chmod(0o755)

    def program(self, name, text):
        self.write(name, "src/main.rs", f'''fn main() {{
    if std::env::args().any(|a| a == "wait") {{ std::io::stdin().read_line(&mut String::new()).unwrap(); }}
    println!("{text} {{}}", bd_gui::LOOK);
}}
''')

    def git(self, repo, *args):
        subprocess.run(["git", "-C", self.root / repo, *args], env=self.env, check=True, capture_output=True)

    def commit(self, repo):
        self.git(repo, "add", "-A")
        self.git(repo, "commit", "-q", "-m", "fixture")

    def dev(self, *args, ok=True, env=None):
        result = subprocess.run([self.tool, *args], env=env or self.env, capture_output=True, text=True,
                                stdin=subprocess.DEVNULL)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def says(self, name):
        return subprocess.check_output([self.state / "current/bin" / name], text=True).strip()

    def live(self):
        return os.readlink(self.state / "current")

    def test_complete_sets_fail_safely_and_restore_from_a_text_console(self):
        self.assertIn("update all", self.dev("update", "bd-ember", ok=False))
        self.dev("update", "core", "bd-ember")
        self.assertEqual((self.says("bd-ember"), self.says("bdctl")), ("one one", "bdctl"))
        self.dev("good")
        first = self.live()

        # Uncommitted work is left out and named.
        self.program("bd-ember", "unfinished")
        self.assertIn("up to date", self.dev("update", "bd-ember"))
        self.assertIn("uncommitted", self.dev("update", "bd-ember"))

        # A broken build and a failed check both leave the live set alone.
        self.write("bd-ember", "src/main.rs", "fn main() { broken }\n")
        self.commit("bd-ember")
        self.assertIn("live set is unchanged", self.dev("update", "bd-ember", ok=False))
        self.program("bd-ember", "two")
        self.write("bd-ember", "scripts/check", "#!/bin/sh\nexit 1\n")
        self.commit("bd-ember")
        self.dev("update", "bd-ember", ok=False)
        self.assertEqual((self.live(), self.says("bd-ember")), (first, "one one"))

        self.write("bd-ember", "scripts/check", "#!/bin/sh\nexit 0\n")
        self.commit("bd-ember")
        self.dev("update", "bd-ember")
        self.assertEqual(self.says("bd-ember"), "two one")

        # A shared library change rebuilds the whole core from one snapshot.
        self.write("bd-gui", "src/lib.rs", 'pub const LOOK: &str = "two";\n')
        self.commit("bd-gui")
        self.dev("update", "bd-settings")
        self.assertEqual([self.says(n) for n in (*CORE, "bd-ember")], ["one two"] * 3 + ["two one"])
        files = json.loads((self.state / "current/manifest.json").read_text())["files"]
        self.assertEqual(len({files[f"bin/{n}"]["commits"]["bd-gui"] for n in CORE}), 1)

        # Two bad updates later, the good set still returns with no checkout,
        # no session variables and only a console.
        self.root.rename(self.root.with_name("gone"))
        console = {"PATH": "/usr/bin:/bin", "TERM": "linux", "XDG_DATA_HOME": str(self.data)}
        self.dev("restore", env=console)
        self.assertEqual([self.says(n) for n in (*CORE, "bd-ember")], ["one one"] * 4)
        launched = self.dev("session", env=console)
        self.assertIn("current/bin/bd-desktop", launched)
        self.assertIn("--split\non", launched)

        # Damage is refused instead of being made live.
        good = self.state / "good/bin/bd-ember"
        good.chmod(0o755)
        good.write_bytes(b"damaged")
        self.assertIn("changed since it was built", self.dev("restore", ok=False))

    def test_running_session_keeps_its_matching_set(self):
        self.dev("update", "core", "bd-ember")
        before = self.live()
        compositor = (self.state / "current/bin/bd-compositor").resolve()
        session = subprocess.Popen([compositor, "wait"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        try:
            self.program("bd-compositor", "new")
            self.commit("bd-compositor")
            self.assertIn("queued", self.dev("update", "core"))
            self.assertEqual(self.live(), before)
            # An app still updates live, and in the queued set.
            self.program("bd-ember", "new")
            self.commit("bd-ember")
            self.dev("update", "bd-ember")
            self.assertEqual((self.says("bd-ember"), self.says("bd-compositor")), ("new one", "one one"))
            self.assertIn("already running", self.dev("session", ok=False))
            self.assertIn("No single matching", self.dev("reload", ok=False))
            self.assertIsNone(session.poll())
        finally:
            session.communicate(b"\n", timeout=5)
        self.dev("session")
        self.assertEqual((self.says("bd-ember"), self.says("bd-compositor")), ("new one", "new one"))


if __name__ == "__main__":
    unittest.main()
