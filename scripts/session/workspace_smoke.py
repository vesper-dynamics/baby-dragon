"""Private nested workspace integration helpers.

The runner starts its own compositor and known synthetic app children. It
never enumerates the host desktop or uses a production control socket.
"""
import json
from pathlib import Path
import socket


def control_credentials(session, descendants, environment):
    for pid in descendants(session.pid):
        try:
            env = environment(pid)
            raw_path = env.get(b"BD_CONTROL_SOCKET")
            raw_token = env.get(b"BD_CONTROL_TOKEN")
            runtime = env.get(b"XDG_RUNTIME_DIR")
            if not raw_path or not raw_token or not runtime:
                continue
            path = Path(raw_path.decode())
            token = raw_token.decode()
            base = Path(runtime.decode())
            if (
                not str(base).startswith("/tmp/bd-session-smoke.")
                or path.parent != base
                or not path.name.startswith("bd-control-")
                or len(token) != 48
                or not path.is_socket()
            ):
                continue
            return path, token
        except (OSError, UnicodeError):
            pass
    return None


def control_request(credentials, action, token=None):
    path, secret = credentials
    with socket.socket(socket.AF_UNIX) as conn:
        conn.settimeout(2)
        conn.connect(str(path))
        request = {
            "version": 1,
            "token": secret if token is None else token,
            "action": action,
        }
        conn.sendall(json.dumps(request).encode() + b"\n")
        # Snapshot size is bounded by the compositor. This is a test only.
        response = conn.makefile("rb").readline(65537)
        if len(response) > 65536:
            raise RuntimeError("workspace fixture response exceeds bound")
        return json.loads(response)


def exercise_workspaces(credentials, until):
    """Two real managed app windows on a disposable 1280×800 output."""
    def request(kind, **fields):
        return control_request(credentials, {"kind": kind, **fields})

    def snapshot():
        snap = request("snapshot")
        assert snap["ok"], snap.get("error")
        return snap

    def by_id(snap, identity):
        return next(w for w in snap["windows"] if w["id"] == identity)

    initial = until(lambda: (s if len((s := snapshot())["windows"]) == 2
                             and all(w.get("geometry") for w in s["windows"]) else None))
    assert initial["workspace"] == 0
    assert initial["tiling"] == [False] * 4
    assert all(not w["tiled"] and w["workspace"] == 0 for w in initial["windows"])
    first, moved = [w["id"] for w in initial["windows"]]

    # An invalid capability or nonexistent window may not change the session.
    assert not control_request(credentials, {
        "kind": "set_tiling", "workspace": 0, "enabled": True,
    }, token="0" * 48)["ok"]
    assert not request("move_window", id="stale-window-id", workspace=1)["ok"]
    assert not request("set_tiling", workspace=99, enabled=True)["ok"]
    assert snapshot()["tiling"] == [False] * 4

    assert request("set_tiling", workspace=0, enabled=True)["ok"]

    def nonoverlap():
        s = snapshot()
        a, b = by_id(s, first), by_id(s, moved)
        if not a["tiled"] or not b["tiled"]:
            return None
        ga, gb = a["geometry"], b["geometry"]
        if not ga or not gb:
            return None
        for g in [ga, gb]:
            assert g["width"] > 0 and g["height"] > 0
            area = s["work_area"]
            assert g["x"] >= area["x"] and g["y"] >= area["y"]
            assert g["x"] + g["width"] <= area["x"] + area["width"]
            assert g["y"] + g["height"] <= area["y"] + area["height"], (g, area)
        def disjoint(x, y):
            return (x["x"] + x["width"] <= y["x"]
                    or y["x"] + y["width"] <= x["x"]
                    or x["y"] + x["height"] <= y["y"]
                    or y["y"] + y["height"] <= x["y"])
        assert disjoint(ga, gb), (ga, gb)
        ca, cb = a.get("committed_geometry"), b.get("committed_geometry")
        if not ca or not cb or not disjoint(ca, cb):
            # Wait for real GPUI clients to commit resized surfaces rather than
            # merely accepting a snapshot of the requested slot geometry.
            return None
        return s

    tiled = until(nonoverlap)
    assert tiled["tiling"] == [True, False, False, False]
    first_area = by_id(tiled, first)["geometry"]
    assert request("move_window", id=moved, workspace=1)["ok"]
    moved_state = until(lambda: (s if by_id((s := snapshot()), moved)["workspace"] == 1
                                 else None))
    assert moved_state["workspace"] == 0
    assert moved_state["tiling"] == [True, False, False, False]

    def expanded():
        s = snapshot()
        current = by_id(s, first)
        g = current.get("geometry")
        return s if (current["tiled"] and g and
                     g["width"] * g["height"] >
                     first_area["width"] * first_area["height"]) else None

    until(expanded)
    assert request("workspace", index=1)["ok"]
    floating = until(lambda: (s if (s := snapshot())["workspace"] == 1
                              and not by_id(s, moved)["tiled"] else None))
    assert floating["tiling"] == [True, False, False, False]
    assert request("set_tiling", workspace=1, enabled=True)["ok"]
    until(lambda: by_id(snapshot(), moved)["tiled"])

    assert request("minimize", id=moved)["ok"]
    until(lambda: by_id(snapshot(), moved)["minimized"])
    assert request("activate", id=moved)["ok"]
    until(lambda: (w if not (w := by_id(snapshot(), moved))["minimized"] and w["tiled"] else None))

    assert request("set_tiling", workspace=1, enabled=False)["ok"]
    restored = until(lambda: (w if not (w := by_id(snapshot(), moved))["tiled"]
                              and w["placement"] == "floating" and w.get("geometry") else None))
    # The compositor fixture checks exact floating restoration; here the
    # two real GPUI clients must leave tiled mode with usable geometry.
    assert restored["geometry"]["width"] > 0 and restored["geometry"]["height"] > 0
    assert snapshot()["tiling"] == [True, False, False, False]
    assert request("workspace", index=0)["ok"]
    assert request("set_tiling", workspace=0, enabled=False)["ok"]
    restored = until(lambda: (w if not (w := by_id(snapshot(), first))["tiled"]
                              and w["placement"] == "floating" and w.get("geometry") else None))
    assert restored["geometry"]["width"] > 0 and restored["geometry"]["height"] > 0
    assert snapshot()["tiling"] == [False] * 4
    print("PASS real suite clients: floating default, authenticated tiling, non-overlap, "
          "reflow, workspace move and independence, minimize/restore, floating recovery", flush=True)
