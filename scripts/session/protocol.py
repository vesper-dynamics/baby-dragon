"""Bounded cooperative same-user control messages; never transmit command strings."""
import json
import os
from pathlib import Path
import socket
import stat
import struct

LIMIT = 16384


def runtime():
    path = Path(os.environ.get("XDG_RUNTIME_DIR", ""))
    if not path.is_absolute() or path.resolve(strict=True) != path:
        raise ValueError("canonical XDG_RUNTIME_DIR required")
    m = path.stat()
    if m.st_uid != os.getuid() or not stat.S_ISDIR(m.st_mode) or m.st_mode & 0o077:
        raise ValueError("private runtime directory required")
    return path


def private_bus():
    root = runtime()
    bus = Path(os.environ.get("BD_PRIVATE_BUS", ""))
    if bus.name != "bus" or bus.parent.parent != root or not bus.parent.name.startswith("bd-session."):
        raise ValueError("explicit Baby Dragon private bus required")
    if bus.parent.resolve(strict=True) != bus.parent:
        raise ValueError("private bus parent changed")
    m = bus.parent.stat()
    if stat.S_IMODE(m.st_mode) != 0o700 or m.st_uid != os.getuid():
        raise ValueError("private bus directory required")
    if os.environ.get("DBUS_SESSION_BUS_ADDRESS") != f"unix:path={bus}":
        raise ValueError("private bus address mismatch")
    m = bus.lstat()
    if not stat.S_ISSOCK(m.st_mode) or m.st_uid != os.getuid():
        raise ValueError("private bus socket unavailable")
    return root


def read_message(conn):
    data = bytearray()
    while b"\n" not in data:
        block = conn.recv(min(4096, LIMIT + 1 - len(data)))
        if not block:
            raise ValueError("connection closed before complete message")
        data.extend(block)
        if len(data) > LIMIT:
            raise ValueError("message exceeds limit")
    line, extra = data.split(b"\n", 1)
    if extra:
        raise ValueError("one request per connection")
    result = json.loads(line)
    if not isinstance(result, dict):
        raise ValueError("expected object")
    return result


def send(conn, message):
    data = json.dumps(message, separators=(",", ":")).encode() + b"\n"
    if len(data) > LIMIT:
        raise ValueError("message exceeds limit")
    conn.sendall(data)


def peer(conn):
    pid, uid, _ = struct.unpack("3i", conn.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, 12))
    if uid != os.getuid():
        raise ValueError("unexpected peer user")
    return pid


def client(action, **fields):
    address = os.environ.get("BD_SESSION_SOCKET")
    cookie = os.environ.get("BD_SESSION_COOKIE")
    if not address or not cookie:
        raise ValueError("not in a supervised Baby Dragon session")
    with socket.socket(socket.AF_UNIX) as conn:
        conn.settimeout(3)
        conn.connect(address)
        send(conn, {"action": action, "cookie": cookie, **fields})
        return read_message(conn)


def capture_shell():
    return {"display": os.environ.get("WAYLAND_DISPLAY", ""),
            "control": os.environ.get("BD_CONTROL_SOCKET", ""),
            "token": os.environ.get("BD_CONTROL_TOKEN", "")}
