# Development priorities

## Current direction: usable first, coherent everywhere

The [shared UX direction](docs/ux-design-direction.md) is the desktop and
app contract. The Dec 30 changes introduce Material Dark/Light roles,
Material Symbols Rounded, shared shape/density and three-way state rules,
inline header menu primitives, floating island composition, a focused
launcher grid and optional contextual focus/media pill. Files, Edit,
Player and Video received the first live-review corrections. These are
development surfaces, not a claim that every UX proposal works.

1. Verify common chrome in real daily use: left hamburger, adjacent menu
   and sidebar, usable drag region, stable navigation, responsive sizing,
   keyboard focus, accessibility and light/dark contrast. Finish Files
   everyday behavior and Player artist/title filtering before expanding apps.
2. Unify launch/search/action behavior and validate Super, Super+Space,
   Alt+Tab and layout switching conflicts. Extend optional islands,
   keyboard/touch interactions and quick controls against actual needs.
3. Keep compositor dependencies explicit: live thumbnails and drag previews,
   dodge-windows, per-display/vertical placement and real backdrop blur
   are not prerequisites for solid surfaces. Design glass later as a complete
   optional layer rather than isolated effects.
4. Verify bd-lock and a working session Polkit agent before daily native
   sessions; leave existing greeter intact. Audit XDG paths and package
   boundaries before installing; apps should update independently and user
   files survive upgrades/uninstall.

## Synweft

Exercise Wayland title bar controls, physical typing, IMEs, clipboard, accessibility and save dialogs using [the Synweft guide](../synweft/docs/interface.md). Next, preserve the activity through restart and resolve external edits before offering in-place saves. Use the [ownership decision](docs/decisions/0003-synweft.md) to keep collaboration storage, document authority, Git and presentation independently testable. Broader observation, persistent attention indexes and a shared service remain future experiments.

## Stabilize the current applications

The [framework](docs/decisions/0002-terminal-framework.md) supports a shared document, a multi-rate monitor and a clean downstream build. Next, stress long lines and retained history, test real device latency over SSH and multiplexers, and compare alternative document storage using identical edit traces. Keep shell submission isolated from document review.

1. Repeat Weft signal handling, job control and the guided local model checks on a Linux PTY with local sockets. Keep the shell usable offline. Require clean release and recovery tests before distribution.
2. Test the shared APIs from clean sibling checkouts. Benchmark large histories, collaborative edits, evidence selection and UI redraws. Capture p95 and p99 alongside memory, workload and machine conditions.
3. Test completion insertion with real shell adapters across both the CLI framework and applications using custom grammars. Preserve machine-readable output, permission checks and direct invocation. Do not extend the router before there is a real need.
4. Let multiple document clients drive scalable storage and participant identity. Require agreement with the bounded CRDT under randomized replay.

## Wider direction

Vesper Linux, the Arch-based distribution using the Baby Dragon desktop and userland, now has a development [live-image profile](docs/live-image.md) with a separate local recovery console and versioned package staging. ISO build and VM boot still need verification. Typed operations, local knowledge and encrypted storage remain wider design directions. Add a shared crate only when it has a clear owner and a tested consumer.

## Deferred exploration

Living Context would connect authorized revisions, commands, observations and evidence across cooperating applications. A possible first experiment is resuming one Weft development task after restart. Full desktop attention management, continuous tracking and cross-application inference remain deferred. No background collection was added.

## Daily-driver suite

Build against the same theme and renderer-neutral interaction contracts; keep
domain code separate from presentation, and require a published, independently
testable app before integrating into the desktop.

- **bd-files (initial available):** native dual panes/tabs, fuzzy filtering, bounded
  previews, reviewed single-item rename/copy/move, mkdir and home Trash. Next:
  multi-selection, recursive copy, bulk rename, archive validation and recovery.
  Files are read-only until explicit Apply; destination collisions fail closed.
- **bd-monitor (initial available):** per-core history graphs, memory, disk/network
  rates, process tree and AMD GPU telemetry; verified pidfd termination review.
  Next expanded sensors and long-running workload measurements.
- **bd-viewer (initial available):** folder navigation, image/PDF viewing, zoom/pan, EXIF,
  display-only rotation and explicit no-overwrite screenshot capture. Next: reviewed
  disk export, native chooser/input and high-refresh performance.
- **bd-edit (initial available):** native standalone code and text editor using
  bd-editor, bd-gui, bd-search and bd-git. Bounded project tree/search, tabs,
  split panes, explicit atomic save/copy and desktop-specific MIME defaults.
  Next real physical input, source grammars and explicit LSP integration.
- **bd-notes (initial available):** ordinary Markdown folders, shared **bd-editor** document storage,
  edit/selection/undo and proposals; the app owns tags, backlinks, fuzzy jump and
  split Markdown preview. No separate editor engine or mandatory database.
- **bd-settings (initial available):** shared appearance, reviewed audio/connectivity
  controls and validated native display startup choices. Apps read confirmed settings; the hub validates drafts and
  writes only on explicit apply. Never change host Plasma settings implicitly.
- **bd-notifications:** private-session D-Bus notification service and themed
  desktop presentation, with actions, dismissal and history.
- **bd-greeter / bd-lock (fixtures available):** isolated greetd framing and private
  session-lock protocol tests. Real authentication and verified presentation/seat
  handoff remain blocked; neither is a production login component. Do not alter
  the host login manager.
- **bd-player MPRIS2:** expose live playback state and deliberate media controls
  over the session bus. No unsolicited playback or changes to the music library.

Use the terminal bd-showcase and native GPUI gallery as reference apps.
Physical accessibility, IME, clipboard, drag-and-drop, mixed-direction text,
SSH/multiplexer behavior and compositor input need real-device validation.

App-specific SVG/PNG assets and desktop entries belong to their apps. Reuse
the established Baby Dragon icon identity and bd-gui control glyphs rather than
inventing unrelated branding. Do not replace existing icons or the mascot.

## Next desktop sequence (2026-12-26)

1. **Implemented:** Shared live theme selection in `~/.config/baby-dragon/settings.json`:
   explicit theme changes persist atomically, open apps reload the palette
   without rewriting it. Invalid or contended files preserve the last palette.
   Two real nested Wayland clients passed live repaint after fixing frame pacing.
2. **First native milestone implemented:** Explicit single-output DRM/KMS, GBM/EGL, udev/libseat and libinput backend. Native build/guard/selection checks pass; validate physical mode, events, VT recovery and exit before extending to multiple outputs, HiDPI and an optional greeter entry alongside Plasma. Keep nested mode and no automatic installation.
3. **Clipboard and screenshot milestones implemented:** two independent private Wayland clients transfer clipboard, primary selection and drag payloads, reject spoofed drag serials and cancel a negotiated drag safely. Opt-in one-shot screencopy passed real isolated full/region/cursor pixel tests. Physical tests and cross-toolkit file drag remain.
4. **MPRIS2 and Now Playing implemented:** bd-player publishes actual playback projection and transport methods; shell displays and deliberately controls its private-session player; authenticated compositor media keys routed once. Tests pass on private D-Bus; restart player and verify KDE/native hardware keys manually.
5. **Mode selection and XWayland implemented:** startup mode choice and opt-in
   KMS VRR, a separate rootless XWayland display with real X11 focus and window
   management. The isolated virtual X11 smoke preserves occupied display slots
   and releases its own sockets. Test physical scanout/VRR, accelerated X11
   and games; mixed X11/Wayland clipboard/grabs are not complete.
6. **Arch packaging:** versioned [split packages](docs/arch-packages.md), a
   shared package group and explicit installed text-VT launcher. No host
   installation, automatic greeter entry or system changes. Physical VT recovery
   and screen locking are prerequisites to a normal login-manager session.
7. First application consumers: bd-files (initial implemented) and bd-monitor
   with shared virtual rows. Files mutations and process termination must be explicit, never
   automatic. Verify targets before applying.


## Day-one desktop plumbing (next phases)

See [desktop plumbing](docs/desktop-plumbing.md) for protocol and security
acceptance boundaries. Add pointer constraints and relative motion, focus-safe
activation, idle notification/inhibition, portal Settings and file chooser,
private Polkit agent protocol foundations, reviewed wallpaper and OSD. Continue
with real trusted authentication/keyring, secure automatic lock/DPMS and
suspend, actual PipeWire ScreenCast consent/stream lifecycle, multi-output
fractional scaling and verified asynchronous presentation. Do not advertise
untested capabilities or enable anything on the host Plasma session.


## Session completeness and native test gates

- Supervised nested lifecycle now exercises startup, one panel recovery,
  clean logout and compositor-crash recovery. Only explicitly selected recorded
  suite app IDs restore; no unreviewed relaunch or personal document tracking.
  Native login-session integration and application-aware save/restore remain.
- XKB layout/variant/options and repeat profiles and native libinput acceleration
  are deliberate startup choices. Multi-output topology planning, safe connector
  identity and device discovery precede integrated multi-output scanout, hotplug,
  per-output scaling and game controller routing.
- Files now has reviewed home Trash restore, Open With/default-app selection,
  and UDisks2 removable-media operations. Physical mount/authorization and
  cross-volume Trash are still to verify.
- Actual isolated PAM/Polkit helper and PipeWire transport fixtures advance the
  secure path; production login, lock, authorization, keyring, restricted
  per-app streams and real consent are still gating. Do not enable host services.
- Shared keyboard focus, native composition, accessible text/caret and action
  semantics pass actual private AT-SPI client tests. Exercise physical
  multilingual input, Orca speech and complete app-specific accessibility.

## Changeable workspace policies

See [workspace policy architecture](docs/decisions/0004-workspace-policy.md):
keep geometry policy independently testable, per-workspace layout choice separate
from window lifetime/floating state, and authoritative snapshots separate from
shell presentation. Extend with additional strategies only against a tested
contract and real consumer. Tabbed stacks, dynamic workspaces, native
multi-monitor and animated workspace previews remain separate followups.


## Changeable shell and appearance

See [shell composition architecture](docs/decisions/0005-shell-composition.md).
Keep applet ordering and panel/dock/island geometry separate from compositor
mechanics and service permissions. Portable reviewed appearance is separate
from the layout. New applets and presentations should reuse the existing
registry and projection; arbitrary executable extensions, installation of
icon/font assets and independent multi-output bars are separate work.

## Daily-driver acceptance gates

Do not equate successful private nested tests or package staging with a
production desktop. Before recommending Vesper Linux as a normal login
session, require reproducible verification of:

1. Trusted native login, secure session-lock presentation, correct PAM
   account and Polkit handling, suspend/resume and keyring lifecycle.
2. Native multi-monitor scanout and hotplug, per-output modes and scaling,
   input delivery and recovery across seat/VT transitions.
3. A consenting portal-driven screen share with restricted per-client
   PipeWire access, revocation on lock/close, and ordinary file dialogs.
4. Accelerated XWayland and real application/game input, clipboard,
   drag-and-drop, idle inhibition and controller behavior.
5. Crash-safe session startup/logout, exact process cleanup, unsaved
   document handling, and a clear recovery path that leaves the previous
   desktop intact.

Start with disposable test sessions and synthetic credentials/devices.
Advance native hardware and login-manager tests only in an explicitly
selected test environment. An ISO or installation is not a prerequisite
for developing these components.


## Installer development

See [two installer layers](docs/installers.md). Keep rootless application
selection and explicit user-local file operations separate from OS
installation. For the OS, validate reviewed full-disk and sibling-Btrfs
plans against disposable images only, preserve the existing installation
and separate home in sibling mode, and prove actual guest installation and
UEFI boot with the VM acceptance contract. No production system installer
or physical disk testing until those gates and the daily-driver gates pass.

### Split shell visual checkpoint (2026-12-30)

Selectable Split and shared motion are implemented; dark/light private Wayland smokes verify date and notifications, compact Apps/search, separate MPRIS mini and legacy layout restoration. Try `./scripts/nested-desktop shared saved --split`. Next: use the real shell, refine animation and icon/chrome consistency, add bounded command and file providers, complete actual system-controls adapters, then extend Spaces to real isolated compartments and add the attention system. Native lock/auth and physical hardware gates still apply.
