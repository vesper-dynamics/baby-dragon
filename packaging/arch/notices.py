"""Record resolved Cargo dependency licenses and bundled notice texts."""
import json
from pathlib import Path
import subprocess
import sys


def notice_text(repo, features):
    command = ["rustup", "run", "1.100.1", "cargo", "metadata", "--offline",
               "--locked", "--format-version", "1", "--filter-platform",
               "x86_64-unknown-linux-gnu"]
    if features:
        command.extend(("--features", features))
    data = json.loads(subprocess.check_output(command, cwd=repo))
    texts = {}
    index = ["Baby Dragon Cargo dependency inventory", "Includes build/test resolution.",
             "License alternatives are recorded as declared, not selected.",
             "Review upstream files before redistributing binaries.", ""]
    for package in sorted(data["packages"], key=lambda p: (p["name"], p["version"])):
        root = Path(package["manifest_path"]).parent
        paths = sorted(p for p in root.iterdir() if p.is_file() and
                       p.name.upper().startswith(("LICENSE", "LICENCE", "COPYING",
                                                  "NOTICE", "COPYRIGHT")))
        declared = package.get("license_file")
        if declared:
            path = root / declared
            if path.is_file() and path not in paths:
                paths.append(path)
        # Some workspaces ship one license at the repository root.
        if not paths and not package["source"]:
            workspace_license = repo / "LICENSE"
            if workspace_license.is_file():
                paths.append(workspace_license)
        refs = []
        for path in paths:
            body = path.read_text(errors="replace").strip()
            if body:
                refs.append(f"{path.name}: {texts.setdefault(body, len(texts) + 1)}")
        origin = package.get("repository") or package.get("source") or "Baby Dragon source"
        index.extend((f"{package['name']} {package['version']} · {package['license'] or 'see license file'}",
                      f"  {origin}",
                      "  " + ("; ".join(refs) or "No bundled top-level notice; review source.")))
    for body, number in texts.items():
        index.extend(("", f"===== [{number}] =====", "", body))
    return "\n".join(index) + "\n"


if __name__ == "__main__":
    output = Path(sys.argv[2])
    output.write_text(notice_text(Path(sys.argv[1]), sys.argv[3] if len(sys.argv) > 3 else ""))
