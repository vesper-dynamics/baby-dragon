"""Build a separate consumer from normalized, unpacked Cargo distributions."""
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parents[2]
LIBRARIES = ("bd-cli", "bd-search", "bd-editor", "bd-terminal", "bd-theme", "bd-ui")


def run(*args, cwd, env):
    subprocess.run(["cargo", *args], cwd=cwd, env=env, check=True)


def check(folder):
    env = dict(os.environ, CARGO_NET_OFFLINE="true", CARGO_TARGET_DIR=str(folder / "target"))
    patches = {}
    manifest = ['[package]', 'name = "standalone-demo"', 'version = "0.1.0"',
                'edition = "2024"', '', '[dependencies]']
    for name in LIBRARIES:
        # Sibling paths can resolve while packing. Only the archived manifests
        # and a temporary local registry patch are available to the consumer.
        config = []
        if name in ("bd-ui", "bd-editor"):
            for dep in (("bd-theme", "bd-search") if name == "bd-ui" else ("bd-search",)):
                config.extend(("--config", f'patch.crates-io.{dep}.path="../{dep}"'))
        run(*config, "package", "--locked", "--allow-dirty", "--no-verify",
            cwd=ROOT / name, env=env)
        archive, = (folder / "target/package").glob(f"{name}-*.crate")
        with tarfile.open(archive) as package:
            package.extractall(folder, filter="data")
        project = folder / archive.stem
        data = tomllib.loads((project / "Cargo.toml").read_text())
        assert data["package"]["name"] == name
        assert (project / "LICENSE").is_file() and (project / "README.md").is_file()
        assert not any("path" in spec for spec in data["dependencies"].values())
        version = data["package"]["version"]
        if name != "bd-search":
            features = ', features = ["files"]' if name == "bd-theme" else ""
            manifest.append(f'{name} = {{version = "={version}"{features}}}')
        patches[name] = project.name

    manifest.extend(["", "[patch.crates-io]"])
    manifest.extend(f'{name} = {{path = "{path}"}}' for name, path in patches.items())
    (folder / "Cargo.toml").write_text("\n".join(manifest) + "\n")
    (folder / "src").mkdir()
    (folder / "src/main.rs").write_text((Path(__file__).parent / "downstream.rs").read_text())
    run("run", "--quiet", cwd=folder, env=env)
    lock = tomllib.loads((folder / "Cargo.lock").read_text())
    local = {p["name"] for p in lock["package"] if "source" not in p}
    assert local == set(LIBRARIES) | {"standalone-demo"}, local
    print("PASS   external consumer built from six .crate archives without Weft or other checkouts")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="bd-consumer-") as temp:
        check(Path(temp))
