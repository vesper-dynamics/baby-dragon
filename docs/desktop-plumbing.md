# Day-one desktop plumbing

The visible shell is only one part of a usable desktop. This checkpoint
separates protocol support, actual behavior and system integration.
Keep the nested-first development workflow and existing host session intact.

## Input, focus and presentation

- Pointer constraints and relative pointer are a paired contract. Honor the
  seat, currently focused surface, geometry, region and constraint lifetime;
  never synthesize genuine relative device data from an absolute-only
  backend. Lock/unlock, confinement, motion and destruction need independent
  protocol clients; real native gameplay and capture release need a physical
  test. Do not promise Halo/Proton compatibility from an XML global alone.
- XDG activation tokens must be tied to recent legitimate input and its
  originating surface/seat, consumed once, bounded and expire. Focus requests
  need authorization even when a client names a target on another workspace.
  Lock, grabs and native escape/recovery continue to win.
- Fractional scaling requires actual logical/output geometry, preferred
  per-surface scale and viewport-backed content. Nested single-output 1–3× fractional scaling now has real viewport,
  logical placement and physical screenshot verification at 1.25×, but
  mixed-DPI and native output mode/scale/hotplug tests remain mandatory.
- Tearing control is a presentation preference, not a guaranteed latency
  figure. Asynchronous page flips must be supported by the actual driver,
  compositor/backend, selected output mode and frame pipeline. Keep the
  synchronized path unless measured/verified; neither unrestricted tearing
  nor zero-latency is promised. See the upstream protocol XML installed with
  Wayland protocols and the upstream [fractional-scale XML](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/staging/fractional-scale/fractional-scale-v1.xml)
  and [tearing-control XML](https://gitlab.freedesktop.org/wayland/wayland-protocols/-/blob/main/staging/tearing-control/tearing-control-v1.xml).

## Idle, inhibition and power

Idle notification reports elapsed time and transitions. Only verified,
visible inhibitors can hold off the relevant idle behavior; remove them
after the surface disappears, the application releases its object or
disconnects. Treat idle tracking separately from privileged power actions.

Real secure session lock is not ready. The current `bd-lock` fixture
validates protocol abandonment but has no verified black-frame presentation
or authentication. Do not automatically blank or suspend a real output,
and do not inhibit system sleep forever while waiting on an unproved
compositor. Native DPMS and logind sleep integration need an explicit
device/seat test and a verified fail-closed path before they are enabled.
A blank framebuffer is not authentication.

## Desktop portal and privileged interaction

The standard XDG portal frontend and a Baby Dragon implementation backend
have different D-Bus names and responsibilities. Stage backend descriptors
and chooser/settings implementations in a private session for development;
never overwrite the host's selected portal or register host services.
Expose only backend interfaces that work. `./scripts/nested-suite shared bottom
--portal` explicitly starts the actual frontend and Baby Dragon backend
on that session's private bus, using temporary frontend configuration and
permission storage; it never changes the host's selected portal. Build
the new `bd-portal` binary first. This opt-in provides only Settings and
FileChooser; the document portal, sandbox-export semantics, ScreenCast
and RemoteDesktop are not enabled by that wrapper.

The private `./scripts/portal-frontend-smoke` invokes the installed
freedesktop frontend through the same shell wrapper and genuine backend.
Settings.Read/ReadAll/SettingChanged and FileChooser.OpenFile/Request.Close
passed with an isolated virtual compositor; no file was approved. Native
physical file-picker interaction and sandboxed-app export remain separate tests. User-approved file selection
does not automatically imply permission to read arbitrary files, write a
save target, or capture a desktop.

ScreenCast/RemoteDesktop needs per-session multiple-step consent, a real
PipeWire node and permission-scoped remote, bounded lifetimes and actual
compositor frames. A mock frame, screenshot protocol alone or dummy node
does not establish screen-sharing support. Do not advertise it until all
these paths, cancellation/revocation and locked-screen behavior pass.

Polkit's authority owns authorization. A native prompt may review a genuine
request only from the trusted authority, for the correct login-session
subject and offered identities. An isolated mock is for protocol and UI
tests only. Production registration, the distro's trusted authentication
helper and cancellation/teardown need an isolated machine with real Polkit
and PAM. A GUI's confirmation button alone must never authorize an
elevated command.

## Wallpaper, OSD and login keyring

A reviewed wallpaper setting is application-owned XDG data. Decode only the
selected, bounded, identity-checked local image, cache the presentation
and fall back safely on failure. Never change the host compositor's
wallpaper. OSD reflects actual workspace state and audio observations;
no optimistic success for an unavailable service or an unperformed action.
Any audio writes must be deliberately routed and enabled.

The current greeter is a private greetd IPC fixture, not an authentication
agent. Automatic GNOME Keyring unlocking belongs to the **trusted greetd PAM
session**, not a new password database, a shell command, or a secret copied
into another process. The upstream [PAM module design](https://wiki.gnome.org/Projects/GnomeKeyring/Pam)
uses the authentication token already obtained by the PAM stack and session
startup to unlock the encrypted login keyring when its password matches.
Passwordless/autologin methods may have no password token; leave the
keyring locked and offer the normal unlock flow, never remove encryption
to suppress a prompt.

Production tests require a disposable machine and synthetic account, real
greetd/PAM authentication, correct logind subject and foreground session,
user session bus/Secret Service registration, error and logout cleanup,
and a recovery console. A controlled test environment must establish
which service owns the user bus; the development private bus intentionally
does not autostart production Secret Service or the user's installed portal.
Do not copy real credentials, modify the installed PAM stack, or change
the host's login manager/keyring while developing. The optional
`./scripts/keyring-smoke` is a synthetic GNOME Keyring login-token/Secret
Service fixture in a fresh mount/net/PID namespace, not a PAM test.
Its actual daemon exited with a capability-dropping failure in the current
executor before Secret Service startup; do not bypass that security check.
Run the smoke in a capable disposable development VM before attempting
real PAM integration.

## Acceptance order

1. Actual Wayland independent-client protocol tests with private runtime and
   safe backend capabilities. Keep hardware actions disabled until verified.
2. Actual private D-Bus portal Settings and file-chooser request lifecycle;
   validate cancellation; verify native controls and real background rendering.
3. Isolated VM real authentication, login/keyring and Polkit helper review,
   plus secure lock and suspend/resume tests. Verify sound/Screencast
   permissions and bounded stream teardown before advertising them.
4. Physical pointer capture release, fullscreen, multi-output DPI and
   presentation/latency measurements on deliberate user-selected hardware.
   Do not modify the existing Plasma session or build/publish a final ISO
   on the strength of development fixtures.


## Next-phase isolated security proof

The installed libpam passed a synthetic account/password + account-validation
fixture in fresh user/mount/network/PID namespaces. The installed official
PolkitAgentSession/helper used a separate private authority with real synthetic
PAM; one correct matching cookie and UID response was observed and deliberately
denied, while wrong password/cancellation sent no authority response. The
greeter checks the Linux peer identity on the private socketpair. These are
real library/helper tests, not a working production login or secure session
lock. `bd-lock/scripts/pam-fixture-check` and
`bd-polkit/scripts/helper-fixture-check` never use host authentication data.
The capability-dropping restriction on GNOME Keyring remains; do not bypass it.

The private `bd-portal/scripts/screencast-smoke` connects actual nested
Wayland screencopy frames to a synthetic-approved PipeWire source; an
independent consumer verified different live colors, stable node identity and
revocation. Denial/EOF before grant produced no node; revoke/active approver
EOF removed the node. This is a transport proof on private PipeWire and a
private bus, not a public ScreenCast capability. Real request/session consent,
a compositor-authorized source and lock revocation, a restricted per-client
PipeWire remote FD, and frontend lifecycle must exist before advertising it.
Neither production secrets nor real desktop frames were accessed.
