"""Verify saved panel geometry through the actual private compositor."""
import json

from session.workspace_smoke import control_request

DOCK_GAP = 8


def write_fixture(directory):
    path = directory / "baby-dragon/panel.json"
    path.parent.mkdir(mode=0o700, exist_ok=True)
    profile = {
        "version": 1, "edge": "top", "presentation": "dock", "reserve": False,
        "applets": ["applications", "pins", "clock"],
        "pins": ["org.babydragon.files.desktop"],
    }
    path.write_text(json.dumps(profile))
    path.chmod(0o600)
    return path


def verify_dock(credentials, until, bottom=False):
    def check():
        snapshot = control_request(credentials, {"kind": "snapshot"})
        if not snapshot["ok"] or snapshot.get("mapped_panels") != 1:
            return None
        panels = snapshot.get("panel_rects", [])
        if len(panels) != 1:
            return None
        width, height = snapshot["output_width"], snapshot["output_height"]
        work = snapshot["work_area"]
        rect = panels[0]
        assert work == {"x": 0, "y": 0, "width": width, "height": height}, work
        assert 0 < rect["width"] < width and 0 < rect["height"] < height, rect
        assert abs(2 * rect["x"] + rect["width"] - width) <= 2, rect
        # A dock floats clear of its screen edge.
        assert rect["y"] == (height - rect["height"] - DOCK_GAP if bottom else DOCK_GAP), rect
        return snapshot
    return until(check)



def verify_default_panel(credentials, until):
    """Malformed preferences must never prevent the ordinary session from starting."""
    def check():
        snapshot = control_request(credentials, {"kind": "snapshot"})
        panels = snapshot.get("panel_rects", [])
        if not snapshot["ok"] or snapshot.get("mapped_panels") != 1 or len(panels) != 1:
            return None
        width, height = snapshot["output_width"], snapshot["output_height"]
        assert panels[0] == {"x": 0, "y": height - 44, "width": width, "height": 44}
        assert snapshot["work_area"] == {"x": 0, "y": 0, "width": width, "height": height - 44}
        return snapshot
    return until(check)
