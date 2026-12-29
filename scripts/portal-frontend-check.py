"""Private frontend routing smoke. No real user session or files."""
import json
import os
from pathlib import Path
import secrets
import time

from gi.repository import Gio, GLib

BUS = "org.freedesktop.portal.Desktop"
BACKEND = "org.freedesktop.impl.portal.desktop.babydragon"
DESKTOP = "/org/freedesktop/portal/desktop"
SETTINGS = "org.freedesktop.portal.Settings"
CHOOSER = "org.freedesktop.portal.FileChooser"


def initial_guard():
    bus = os.environ.get("BD_PRIVATE_BUS", "")
    if (not bus.startswith("/tmp/bd-portal-front.")
            or os.environ.get("DBUS_SESSION_BUS_ADDRESS") != "unix:path=" + bus
            or not os.environ.get("XDG_CONFIG_HOME", "").startswith("/tmp/bd-portal-front.")
            or not os.environ.get("HOME", "").startswith("/tmp/bd-portal-front.")):
        raise SystemExit("Run only inside the disposable portal-frontend-smoke runner")


def main():
    initial_guard()
    conn = Gio.bus_get_sync(Gio.BusType.SESSION, None)

    def call(dest, path, interface, method, values=None, signature=None, timeout=8000):
        return conn.call_sync(dest, path, interface, method, values,
                              GLib.VariantType.new(signature) if signature else None,
                              Gio.DBusCallFlags.NONE, timeout, None)

    def owner(name):
        value = call("org.freedesktop.DBus", "/org/freedesktop/DBus",
                     "org.freedesktop.DBus", "NameHasOwner", GLib.Variant("(s)", (name,)), "(b)")
        return value.unpack()[0]

    def wait_for(predicate, label, seconds=10):
        deadline = time.monotonic() + seconds
        context = GLib.MainContext.default()
        while time.monotonic() < deadline:
            while context.pending():
                context.iteration(False)
            if predicate():
                return
            time.sleep(.05)
        raise RuntimeError(f"Timed out: {label}")

    wait_for(lambda: owner(BACKEND) and owner(BUS), "both private portal names")

    def scalar(value):
        while value.get_type_string() == "v":
            value = value.get_variant()
        return value.unpack()

    def scheme():
        reply = call(BUS, DESKTOP, SETTINGS, "Read",
                     GLib.Variant("(ss)", ("org.freedesktop.appearance", "color-scheme")), "(v)")
        return scalar(reply.get_child_value(0))

    assert scheme() == 1, "initial Vesper palette should prefer dark"
    all_settings = call(BUS, DESKTOP, SETTINGS, "ReadAll",
                        GLib.Variant("(as)", (["org.freedesktop.appearance"],)), "(a{sa{sv}})")
    assert "org.freedesktop.appearance" in all_settings.unpack()[0]
    events = []

    def signal(_conn, _sender, _path, _interface, _name, params, _data):
        namespace, name = params.get_child_value(0).unpack(), params.get_child_value(1).unpack()
        value = scalar(params.get_child_value(2))
        if namespace == "org.freedesktop.appearance" and name == "color-scheme":
            events.append(value)

    subscription = conn.signal_subscribe(BUS, SETTINGS, "SettingChanged", DESKTOP, None,
                                         Gio.DBusSignalFlags.NONE, signal, None)
    try:
        config = Path(os.environ["XDG_CONFIG_HOME"]) / "baby-dragon/settings.json"
        draft = config.with_name("settings.fixture")
        draft.write_text(json.dumps({"theme": "dawn"}))
        os.replace(draft, config)
        wait_for(lambda: 2 in events, "frontend SettingsChanged signal")
        assert scheme() == 2, "Dawn palette should prefer light"
    finally:
        conn.signal_unsubscribe(subscription)
    print("PASS real XDG frontend Settings.Read/ReadAll/SettingChanged via Baby Dragon")

    # This request is made on a persistent private connection so Close belongs
    # to the same requesting identity. No file or folder is ever approved.
    token = "bdportal_" + secrets.token_hex(8)
    options = {
        "handle_token": GLib.Variant("s", token),
        "multiple": GLib.Variant("b", False),
        "directory": GLib.Variant("b", False),
        "modal": GLib.Variant("b", True),
        "current_folder": GLib.Variant("ay", os.fsencode(os.environ["HOME"]) + b"\0"),
    }
    result = call(BUS, DESKTOP, CHOOSER, "OpenFile",
                  GLib.Variant("(ssa{sv})", ("", "Synthetic portal chooser", options)), "(o)")
    handle = result.unpack()[0]
    assert handle.startswith(DESKTOP + "/request/") and handle.endswith("/" + token)
    # Wait for the backend request interface. Its actual cancellation is the
    # useful test; a frontend-only request handle isn't enough evidence.
    def backend_request_exists():
        try:
            reply = call(BACKEND, handle, "org.freedesktop.DBus.Introspectable",
                         "Introspect", None, "(s)", 1000)
            return "org.freedesktop.impl.portal.Request" in reply.unpack()[0]
        except GLib.Error:
            return False

    wait_for(backend_request_exists, "backend file request")
    call(BUS, handle, "org.freedesktop.portal.Request", "Close", None, "()")
    wait_for(lambda: not backend_request_exists(), "backend request closure")
    print("PASS real XDG frontend OpenFile/Close routed to Baby Dragon with no approved file")


if __name__ == "__main__":
    main()
