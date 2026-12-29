"""Bounded checkpoint containing only independently allowlisted application IDs."""
import fcntl
import json
import os
from pathlib import Path
import secrets
import stat

APPS = frozenset(("bd-files", "bd-monitor", "bd-viewer", "bd-settings", "bd-notes", "bd-edit",
                  "bd-player", "bd-video", "bd-convert", "bd-mp3diags", "synweft"))
LIMIT = 8192
FLAGS = os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC


def validate(data):
    if not isinstance(data, dict) or set(data) != {"version", "apps", "status"}:
        raise ValueError("invalid session checkpoint keys")
    if type(data["version"]) is not int or data["version"] != 1:
        raise ValueError("unsupported session checkpoint")
    if data["status"] not in ("running", "clean", "crashed"):
        raise ValueError("invalid session status")
    apps = data["apps"]
    if (not isinstance(apps, list) or len(apps) > len(APPS)
            or any(not isinstance(x, str) or x not in APPS for x in apps)
            or len(set(apps)) != len(apps)):
        raise ValueError("checkpoint contains unsupported or duplicate apps")
    return set(apps), data["status"]


def open_parent(path):
    if not path.is_absolute() or path.name in ("", ".", ".."):
        raise ValueError("state must be an absolute file path")
    parent = path.parent
    if parent.resolve(strict=True) != parent:
        raise ValueError("state directory must be canonical")
    fd = os.open(parent, os.O_RDONLY | os.O_DIRECTORY | FLAGS)
    m = os.fstat(fd)
    if m.st_uid != os.getuid() or m.st_mode & 0o022:
        os.close(fd)
        raise ValueError("state directory must be owned and not group/world writable")
    return fd


def regular_private(fd):
    m = os.fstat(fd)
    if (not stat.S_ISREG(m.st_mode) or m.st_uid != os.getuid()
            or m.st_nlink != 1 or stat.S_IMODE(m.st_mode) != 0o600):
        raise ValueError("checkpoint and lock must be private regular files (0600)")
    return m


def read_at(dirfd, name):
    try:
        fd = os.open(name, os.O_RDONLY | FLAGS, dir_fd=dirfd)
    except FileNotFoundError:
        return None
    with os.fdopen(fd, "rb") as f:
        before = regular_private(fd)
        data = f.read(LIMIT + 1)
        after = os.fstat(fd)
        if len(data) > LIMIT or (before.st_ino, before.st_mtime_ns, before.st_size) != (
                after.st_ino, after.st_mtime_ns, after.st_size):
            raise ValueError("oversized or changing checkpoint")
        validate(json.loads(data))
        return data, (before.st_dev, before.st_ino, before.st_mtime_ns, before.st_size)


def inspect(path):
    fd = open_parent(path)
    try:
        result = read_at(fd, path.name)
        return validate(json.loads(result[0])) if result else (set(), "clean")
    finally:
        os.close(fd)


class State:
    """One explicitly chosen application-owned state and sibling lock.
    No writes until checkpoint() and fail closed if a noncooperating editor changes it.
    """
    def __init__(self, path):
        self.path = path
        self.dirfd = open_parent(path)
        self.lockfd = None
        try:
            self.lockfd = os.open("." + path.name + ".lock", os.O_RDWR | os.O_CREAT | FLAGS,
                                  0o600, dir_fd=self.dirfd)
            regular_private(self.lockfd)
            fcntl.flock(self.lockfd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            self.before = read_at(self.dirfd, path.name)
            self.apps, self.status = validate(json.loads(self.before[0])) if self.before else (set(), "clean")
        except BaseException:
            self.close()
            raise

    def checkpoint(self, apps, status):
        data = {"version": 1, "apps": sorted(apps), "status": status}
        validate(data)
        payload = (json.dumps(data, separators=(",", ":")) + "\n").encode()
        # Revalidation prevents overwriting a checkpoint modified since opening.
        if read_at(self.dirfd, self.path.name) != self.before:
            raise ValueError("checkpoint changed externally")
        current = os.stat(self.path.parent, follow_symlinks=False)
        held = os.fstat(self.dirfd)
        if (current.st_dev, current.st_ino) != (held.st_dev, held.st_ino):
            raise ValueError("checkpoint directory changed")
        temporary = ".bd-session-writing-" + secrets.token_hex(12)
        try:
            fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | FLAGS,
                         0o600, dir_fd=self.dirfd)
            with os.fdopen(fd, "wb") as f:
                f.write(payload)
                f.flush()
                os.fsync(f.fileno())
            if read_at(self.dirfd, self.path.name) != self.before:
                raise ValueError("checkpoint changed during staging")
            if self.before is None:
                # Do not clobber a newly appeared file.
                os.link(temporary, self.path.name, src_dir_fd=self.dirfd,
                        dst_dir_fd=self.dirfd, follow_symlinks=False)
                os.unlink(temporary, dir_fd=self.dirfd)
            else:
                os.replace(temporary, self.path.name, src_dir_fd=self.dirfd, dst_dir_fd=self.dirfd)
            os.fsync(self.dirfd)
            self.before = read_at(self.dirfd, self.path.name)
        finally:
            try:
                os.unlink(temporary, dir_fd=self.dirfd)
            except FileNotFoundError:
                pass

    def close(self):
        if self.lockfd is not None:
            os.close(self.lockfd)
            self.lockfd = None
        if self.dirfd is not None:
            os.close(self.dirfd)
            self.dirfd = None
