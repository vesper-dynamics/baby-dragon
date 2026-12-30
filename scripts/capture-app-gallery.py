"""Private native app gallery: synthetic fixture inputs, genuine Wayland frames."""
import json
import os
from pathlib import Path
import socket
import subprocess
import tempfile
import time

root = Path(os.environ["ROOT"]).parent
tmp = Path(os.environ["TMPROOT"])
logs = Path(os.environ["LOGS"])
assert tmp.name.startswith("bd-daily-driver-smoke.")
assert os.environ["BD_DAILY_SMOKE"] == "private"
assert "WAYLAND_DISPLAY" not in os.environ and "DISPLAY" not in os.environ
host_env = dict(os.environ, WAYLAND_DISPLAY="bd-host")
nested_env = dict(os.environ, WAYLAND_DISPLAY="bd-dragon-1")
wallpaper = root / "bd-desktop/assets/wallpapers/vesper-dusk-16x9.png"
capture = root / "bd-desktop/target/debug/examples/appearance-capture"


def fixture():
    files = tmp / "Projects"
    files.mkdir()
    for folder in ("Documents", "Music", "Pictures", "Downloads", "Archives"):
        (files / folder).mkdir()
    (files / "README.md").write_text("# Sample project\nA disposable Baby Dragon example.\n")
    (files / "tasks.csv").write_text("task,status\nreview,ready\ntest,pending\n")
    (files / "settings.json").write_text('{"theme":"dark"}\n')
    project = files / "vesper-shell"
    (project / "src").mkdir(parents=True)
    (project / "README.md").write_text("# Vesper Shell\n\nA quiet workspace.\n\n- Review the design\n- Test the interface\n")
    (project / "src/main.rs").write_text('// Synthetic source fixture\nfn main() {\n    let desktop = "Baby Dragon";\n    println!("{desktop}");\n}\n')
    (project / "Cargo.toml").write_text('[package]\nname = "sample"\nversion = "0.1.0"\n')
    music = tmp / "Music"
    music.mkdir()
    for folder in ("Albums", "Compilations", "Instrumental", "Live"):
        (music / folder).mkdir()
    tracks = []
    for i, (title, artist) in enumerate([
        ("North garden", "Morning Studio"), ("Open road", "Morning Studio"),
        ("Still water", "Quiet Ensemble"), ("Night sky", "Quiet Ensemble"),
        ("Daybreak", "Morning Studio"), ("Cloud atlas", "Quiet Ensemble"),
    ], 1):
        # Silent WAV files with illustrative metadata, not actual music.
        path = music / f"{i:02d} - {title}.wav"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i",
                        "anullsrc=r=8000:cl=mono", "-t", "2", "-metadata", f"title={title}",
                        "-metadata", f"artist={artist}", str(path)], check=True)
        tracks.append(dict(path=str(path), title=title, artist=artist,
                           folder_name="Music", format="WAV", file_size=path.stat().st_size))
    config = tmp / "config/bd-player"
    config.mkdir()
    (config / "session.json").write_text(json.dumps(dict(
        current_folder=str(music), queues=[dict(name="Favorites", tracks=tracks[:3], current_index=0),
                                         dict(name="Road trip", tracks=tracks[3:], current_index=None)],
        active_queue=0, volume=0.8, shuffle=False, repeat="Off")))
    converter = tmp / "Demo Album"
    converter.mkdir()
    subprocess.run([root / "bd-convert/scripts/fixture", converter], check=True)
    import shutil
    for i, title in [(2, "North garden"), (3, "Open road"), (4, "Still water")]:
        shutil.copyfile(converter / "01 - Fixture Track.flac", converter / f"{i:02d} - {title}.flac")
    diagnostics = tmp / "Diagnostic Album"
    diagnostics.mkdir()
    clean = diagnostics / "01 - Clean.mp3"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i",
                    "anullsrc=r=44100:cl=stereo", "-t", "1", "-c:a", "libmp3lame",
                    "-b:a", "192k", "-metadata", "title=Silent fixture", clean], check=True)
    for name in ("02 - End padding", "03 - Clean", "04 - Clean", "05 - Junk"):
        shutil.copyfile(clean, diagnostics / f"{name}.mp3")
    with (diagnostics / "02 - End padding.mp3").open("ab") as f:
        f.write(bytes(64))
    with (diagnostics / "05 - Junk.mp3").open("ab") as f:
        f.write(b"Synthetic trailing junk")
    monitor = tmp / "monitor"
    subprocess.run([root / "bd-monitor/scripts/fixture", monitor], check=True)
    pictures = tmp / "Pictures"
    subprocess.run([root / "bd-viewer/scripts/fixture", pictures], check=True)
    shutil.copyfile(wallpaper, pictures / "Vesper Dusk.png")
    notebook = tmp / "Notebook"
    (notebook / "Projects").mkdir(parents=True)
    overview = notebook / "01-Overview.md"
    overview.write_text("# Baby Dragon Notebook\n\nA quiet workspace for everyday tasks.\n\n## Next steps\n- Review the design\n- Test the interface\n- Keep the content first\n\n#desktop #rust\n[[Projects/Design]]\n")
    (notebook / "Projects/Design.md").write_text("# Design\nSee [[01-Overview]].\n")
    (notebook / "Release.md").write_text("# Release notes\nA synthetic example.\n")
    video_dir = Path(tempfile.mkdtemp(prefix="bd-video-smoke.", dir="/tmp"))
    clip = video_dir / "Vesper Dusk.mp4"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", wallpaper, "-vf",
                    "scale=1920:1080,zoompan=z='1+0.0005*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=240:s=1280x720:fps=24",
                    "-t", "10", "-pix_fmt", "yuv420p", "-c:v", "libx264", "-threads", "2", "-an", clip],
                   check=True)
    return [
        ("bd-files", [files]), ("bd-edit", ["--split", project, project / "README.md", project / "src/main.rs"]),
        ("bd-player", [music]), ("bd-video", ["--private-fixture", clip]),
        ("bd-convert", [converter]), ("bd-monitor", ["--fixture", monitor]),
        ("bd-viewer", [pictures / "Vesper Dusk.png"]), ("bd-notes", [notebook]),
        ("bd-settings", ["--fixture", "appearance"]), ("synweft", ["--file", overview]),
        ("bd-mp3diags", [diagnostics]),
    ]


def wait(test, label, timeout=12):
    until = time.monotonic() + timeout
    while time.monotonic() < until:
        try:
            value = test()
            if value:
                return value
        except (OSError, ValueError, KeyError):
            pass
        time.sleep(0.1)
    raise RuntimeError(label)


def snapshot(comp, action=None):
    for child in Path(f"/proc/{comp.pid}/task/{comp.pid}/children").read_text().split():
        try:
            env = dict(x.split(b"=", 1) for x in Path(f"/proc/{child}/environ").read_bytes().split(b"\0") if b"=" in x)
            if b"BD_CONTROL_SOCKET" not in env or b"BD_CONTROL_TOKEN" not in env:
                continue
            with socket.socket(socket.AF_UNIX) as stream:
                stream.settimeout(1.0)
                stream.connect(env[b"BD_CONTROL_SOCKET"])
                stream.sendall(json.dumps({"version": 1, "token": env[b"BD_CONTROL_TOKEN"].decode(),
                                            "action": action or {"kind": "snapshot"}}).encode() + b"\n")
                state = json.loads(stream.makefile("rb").readline())
                if state.get("ok"):
                    return state
        except (OSError, ValueError, KeyError):
            pass
    return {}


def stop(proc):
    if proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()


def run():
    apps = fixture()
    with (logs / "host.log").open("w") as host_log, (logs / "comp.log").open("w") as comp_log:
        host = subprocess.Popen(["kwin_wayland", "--virtual", "--no-lockscreen", "--no-global-shortcuts",
                                 "--no-kactivities", "--socket", "bd-host", "--width", "1440", "--height", "900"],
                                env=host_env, stdout=host_log, stderr=subprocess.STDOUT)
        try:
            wait(lambda: (tmp / "run/bd-host").is_socket(), "virtual host socket")
            comp = subprocess.Popen([root / "bd-compositor/target/debug/bd-compositor", "--nested",
                                     "--screencopy", "on", "--shell-program", "/usr/bin/sleep", "--shell-arg", "240"],
                                    env=host_env, stdout=comp_log, stderr=subprocess.STDOUT)
            try:
                wait(lambda: (tmp / "run/bd-dragon-1").is_socket(), "private compositor socket")
                wait(lambda: snapshot(comp).get("ok"), "private compositor ready")
                # Tile each single synthetic window into the available work area
                # so the full header, controls and bottom content are visible.
                state = snapshot(comp, {"kind": "set_tiling", "workspace": 0, "enabled": True})
                assert state.get("tiling", [False])[0], "fixture tiling not enabled"
                failures = []
                for name, args in apps:
                    print("Capture", name, flush=True)
                    with (logs / f"{name}.log").open("w") as app_log:
                        app = subprocess.Popen([root / name / "target/debug" / name, *args],
                                               env=nested_env, stdout=app_log, stderr=subprocess.STDOUT)
                        try:
                            wait(lambda: any(w.get("committed_geometry") and w.get("tiled") for w in snapshot(comp).get("windows", [])),
                                 f"{name} window mapped")
                            time.sleep(1.2)
                            if app.poll() is not None:
                                raise RuntimeError(f"{name} exited before capture")
                            subprocess.run([capture, logs / f"{name}.png"], env=nested_env,
                                           check=True, timeout=8)
                            print("PASS", name, flush=True)
                        except (RuntimeError, subprocess.SubprocessError) as error:
                            print("FAIL", name, error, flush=True)
                            failures.append(name)
                        finally:
                            stop(app)
                        wait(lambda: snapshot(comp).get("windows") == [], "window closed")
                if failures:
                    raise SystemExit("Failed to capture: " + ", ".join(failures))
            finally:
                stop(comp)
        finally:
            stop(host)


if __name__ == "__main__":
    run()
