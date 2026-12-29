# Supervised nested development session

Use from an ordinary desktop terminal with the sibling compositor and suite
applications already built:

    ./scripts/session-desktop

This opens a private nested Baby Dragon computer. It does not install a
login manager, touch physical VT/DRM, replace the host session, or track
applications opened on the host. The compositor and shell have independent
startup; the supervisor waits for its actual panel or dock to map (reservation is optional). A
nonzero panel exit triggers at most one restart without relaunching apps
when the optional portal wrapper is not enabled. A failed portal wrapper
ends the private session rather than restarting duplicate D-Bus service owners.
A second failure or compositor exit stops the private session.

Optional persistence is **explicit**. Create/select an owned directory
with no group/world write permission, then:

    ./scripts/session-desktop --state /absolute/session-dir/session.json
    ./scripts/session-desktop --state /absolute/session-dir/session.json --list-restore
    ./scripts/session-desktop --state /absolute/session-dir/session.json --restore bd-files

Repeat --restore for independently chosen recorded application IDs. No
automatic restoring occurs. If the checkpoint is malformed, untrusted,
locked, or stale, refuse or report the write failure. Checkpoint JSON
contains only schema version, clean/crashed/running status and bounded
application IDs, never command arguments, personal paths, open documents,
window titles, passwords or environment variables. The private 0600
checkpoint and sibling lock are cooperative; atomic staging and fresh
identity/content checks are not guarantees against every hostile race.

Use the in-session terminal:

    bd-session status
    bd-session launch bd-files
    bd-session restore bd-files
    bd-session logout
    bd-session logout --confirm

Logout without --confirm displays managed app names and instructions.
Save drafts before confirmed logout: it terminates exact managed children,
not a graceful application-specific document-save protocol. Closing the
nested compositor also ends the session. Existing untrusted external or
terminal descendant apps are not enumerated, terminated by this supervisor
or restored. The nested compositor owns its own launcher/terminal child
lifecycle. No process-name or process-group scanning: the supervisor keeps
Popen handles and Linux pidfds for direct compositor, panel and managed
application children, waits, and escalates only those remaining children.

Only known native GUI suite apps (Files, Monitor, Viewer, Settings, Notes,
Player, MP3 Diags, Edit and Synweft) have launch shims in the disposable
staged catalog. Ordinary launch icons route through the same explicit
manager. A one-path request to Files, Viewer or Notes, and up to sixteen literal
absolute paths for Edit, are permitted but never stored. The staged desktop
provides Vesper-specific text MIME defaults for Edit without rewriting any
user association file. Explicit user MIME choices take precedence. Restore starts the selected app with no
arguments. Terminals, ad-hoc commands, app-created descendants and document
or window layout restoration remain out of scope. --portal explicitly
uses the existing private portal shell helper; no host portal registration.
An explicit --scale FACTOR or --input-profile /absolute/profile.json is
passed unchanged to the nested compositor for its own validation. No default
profile or host input/scaling settings are changed. The default shell
fallback is a reserved bottom panel. A valid explicitly saved
`baby-dragon/panel.json` takes precedence over the fallback; use
`--edge top` or `--edge bottom` to temporarily override placement without
writing the layout. Dock mode can remain non-reserving. Readiness uses the
compositor's mapped panel projection rather than assuming precisely 44
reserved logical pixels.

## Checks

    python3 -m unittest discover -s tests -p test_session.py
    ./scripts/session-smoke

The smoke uses a fresh mount/network/PID namespace, private tmpfs and HOME,
virtual KWin and a real nested compositor. It verifies managed Files
mapping, one panel kill/restart with the Files PID unchanged, clean logout,
no implicit restoration, explicitly selected restoration, compositor-crash
checkpoint and exact owned app reap, and reviewed startup restoration with explicit scale and input profile.
An unrelated synthetic process survives logout. The actual hardware
native session, unsaved-document coordination, physical interaction,
and real portal export are not covered by this smoke. The optional portal
wrapper crash path is checked when the private frontend/backend binaries and
GDBus are available; it refuses a duplicate service restart, reaps managed apps and confirms
that the original panel/helper processes exit after the private bus closes.
