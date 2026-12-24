"""Verify shell → foreground TUI → shell in a disposable controlling PTY."""
from pathlib import Path
import runpy
import shlex
import tempfile
import termios

PROJECTS = Path(__file__).resolve().parents[2]
WEFT = PROJECTS / "weft"
PTY = runpy.run_path(str(WEFT / "scripts" / "pty-test.py"))
BROWSER = PROJECTS / "bd-process" / "target" / "release" / "bdprocess"
GALLERY = PROJECTS / "bd-showcase" / "target" / "release" / "bdshowcase"
APPLICATIONS = (
    ([str(BROWSER), "tui", "--paused", "--filter", "^bdprocess$"], b"Paused", b"Navigation"),
    ([str(GALLERY), "run", "--page", "Layout"], b"Library", b"Gallery controls"),
    ([str(GALLERY), "run", "--page", "Monitor"], b"Processes", b"Gallery controls"),
    ([str(GALLERY), "run", "--page", "Editor"], b"1000000", b"Gallery controls"),
)


def check(binary, *options):
    with tempfile.TemporaryDirectory() as home:
        shell = PTY["Session"](home, "--clean", *options, binary=binary)
        try:
            shell.expect(PTY["START"])
            shell.command(b"value=preserved", PTY["START"])
            for command, title, help_title in APPLICATIONS:
                shell.send(shlex.join(command).encode() + b"\r")
                shell.expect(title, after=b"\x1b[?1049h")
                shell.send(b"?")
                shell.expect(help_title)
                if command[0] == str(GALLERY):
                    # The modal captures ordinary shortcuts, including q.
                    shell.send(b"\r")
                shell.send(b"q")
                shell.expect(PTY["START"], after=b"\x1b[?1049l")
                shell.command(b'echo "$value:$?"', b"\r\npreserved:0\r\n")
            shell.send(b"exit 0\r")
            PTY["wait_exit"](shell, 0)
            assert termios.tcgetattr(shell.fd)[3] & termios.ICANON
        finally:
            shell.close()


if __name__ == "__main__":
    check(WEFT / "weft", "--offline")
    check(WEFT / "target" / "release" / "weft-standalone")
    print("PASS   offline and standalone Weft · foreground bdprocess and bdshowcase · state, status and terminal restored")
