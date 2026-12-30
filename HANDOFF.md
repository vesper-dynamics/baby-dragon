# Integration checkpoint · 0.5.0-dev

**Development only.** [revisions.toml](revisions.toml) pins the sibling repositories.

## 2026-12-30 · Shared UX and visual integration checkpoint

The shared design direction is integrated into the root README, contributor
and agent guidance, coding standards, shell composition decision, distribution
design, roadmap and focused topics. Material-first, content-first, familiar
iconography, spatially anchored controls, dependable window dragging and
independent appearance/layout are product contracts, not only a design note.

The actual optional islands shell was captured in both neutral Dark and Light,
with the Apps grid, focus timer, calendar and private notifications. The
current native app binaries were rebuilt and captured on a single isolated
virtual Wayland output: Files, Edit, Player, Video, Convert, Monitor, Viewer,
Notes, Settings, Synweft and MP3 Diags. Ember's own private fixture captured
its terminal, splits and settings. All images show real application pixels
with disposable files, silent metadata fixtures and the approved wallpaper.
The gallery retains genuine terminal captures from the unchanged terminal apps;
the shell source and native captures are committed in the owning repositories.

The new gallery fixture tiles one window at a time to avoid clipped controls.
The checkpoint records 35 guided projects plus the three independent native
terminal references (bd-pty, bd-terminal-view and bd-ember).
Existing visual regression probes sometimes failed to map concurrent virtual
displays; the sequential capture fixture succeeded. These screenshots prove
rendering, not full interaction or native hardware readiness. Previous full
integration checks are preserved below as historical results. Do not treat
this visual checkpoint as a new package release, physical login/lock test or
production installation. Super+Space unification, true blur, live window
previews, per-display/vertical islands and complete accessibility remain
development work.

## 2026-12-29 · Stability checkpoint before new graphics features

All 39 sibling/local repositories were compared directly with their GitHub
branch tips. The 35-project strict aggregate check and separate Player/MP3
Diags Rust checks passed (728 test passes across feature sets), the C++
MP3 Diags Release/CTest smoke passed, and the consumer built from six
normalized Cargo archives. The combined DRM/XWayland build and tests
passed without running on a physical seat.

Private integration verified actual launcher/task identity and lifetime,
notifications/tray, screencopy at 1× and 1.25×, supervised session crash
recovery and window operations, cross-app theme sync, XDG Settings/file
request frontend, XWayland mapping/focus/teardown, lock protocol probe,
synthetic PAM success/denial/cancel/unknown, official Polkit helper with a
denying mock authority, private PipeWire frame/revoke and AT-SPI actions.

The encrypted GNOME Keyring fixture now passes. The test maps the ordinary
caller UID, mounts a fresh private tmpfs with namespace-only capabilities,
then drops every capability and sets no-new-privileges before starting the
daemon. Synthetic login-token store, encrypted backing-file check, fresh
login unlock, retrieve and clear passed. It proves the provider fixture,
not production PAM login or real user keyring auto-unlock.

Use `./scripts/check --all` for mapped and standalone Rust projects,
`./scripts/check --integration` for the isolated desktop fixtures (build
the local application binaries first), and `./scripts/native-desktop --build`
for the separately staged DRM/XWayland binary. Missing optional system
dependencies or fixture errors are reported rather than silently skipped.
No host session, package installation, physical disk or credentials changed.
Continue with disposable VM boot/install and first daily-use sessions;
physical display hotplug, suspend/resume, native login/secure locking,
actual audio/gaming and public screen-sharing consent remain acceptance
gates. Keep HDR separate until these are reliable.

## 2026-12-29 · Everyday Spool Git workflows

Spool and bd-git now support reviewed fetch/pull/push, cached upstream and
local branch merge/rebase, remote tracking, amend, cherry-pick/revert,
stash inspect/save/apply/pop/drop, local tags, hunk unstage and explicit
conflict recovery. Normal push and fast-forward pull refuse divergence;
the distinct reviewed rewrite uses the exact remote lease. Git and the
configured editor get normal terminal ownership only after user action.
Thirteen Git tests, six Spool tests, actual disposable PTY menu/stash/editor/
push integration and real isolated terminal screenshot passed. Synweft's
21 standard tests and Edit's downstream check passed. Live SSH/HTTPS login,
interactive rebase ordering and remote configuration management remain
outside verified support. No actual personal Git repositories or remotes
were used in tests.

## 2026-12-29 · Everyday application presentation

Edit and Files established the shared compact-header convention. The
remaining native apps now give the content priority: Activity, Notes,
Viewer, Player, Video, Convert, MP3 Diags, Monitor, Settings and Synweft
use calmer shared controls, unified headers where practical, and contextual
actions. Keep media transport, category navigation, selected-file reviews,
confirmation gates and meaningful statuses visible when they are needed.
Installer, Greeter and Polkit remain explicitly labeled development
fixtures with their existing virtual/mock safety boundaries intact.
Real isolated graphical captures replace the previous gallery images;
Video now uses the synthetic Vesper Dusk clip. Application check suites
and private native visual checks passed, including media/conversion,
Activity pause and reviewed clear, Settings taskbar Save/reanchor, and
the fourteen staged launchers with actual Files minimize/restore/close.
Not a physical hardware, production authentication or install test.
No host settings or personal media/documents changed.

## 2026-12-29 · Native audio converter

[Baby Dragon Convert](https://github.com/vesper-dynamics/bd-convert) provides
explicit local batch FLAC-to-MP3 conversion with LAME V0 as the default,
reviewed destinations, standard ID3 tags, embedded cover preservation,
sequential progress/cancellation, and CLI preview-by-default. Synthetic
native headless conversion verified actual MP3 codec, sample rate, duration,
six metadata tags and byte-identical embedded artwork. Real isolated
Wayland pointer clicks reviewed and converted four silent FLACs, with all
original SHA-256 hashes unchanged. Late output collision, stale input and
cancel refusal verified. The native suite now stages 13 launcher entries
and 16 built commands; the gallery includes the actual converter window.
Arch package/live profile source expanded, but no host installation, image
build, release, or personal media conversion. The Video pin includes its
independently published Concept B icon update.

## 2026-12-29 · Movie player gallery

The Video gallery card now uses an explicit user-selected movie still from
*Good Will Hunting* (1997), rendered by the real player in a private nested
Wayland environment. A read-only bind mount gave the movie a neutral display
name, with audio directed to null. The original media remains unchanged.
Only one PNG screenshot is published, with attribution and a license caveat;
no movie, soundtrack, source location or other frames are distributed.
The reproducible synthetic smoke test remains unchanged.

## 2026-12-29 · Immersive fullscreen movie playback

Responding to real user testing, bd-video now fills the output without
reserving toolbar or transport space. Pointer motion reveals both controls
as fading overlays, focus returns to the player when they disappear, and
Escape restores the ordinary window. Actual synthetic nested Wayland test
checked fullscreen geometry, exact image pixels across reveal/hide, volume
button response, Escape after clicking a vanished control, and playback.
The local binary was rebuilt and atomically replaced without interrupting
the user's already-running process. No host changes or media edits.

## 2026-12-29 · Native movie player

[Baby Dragon Video](https://github.com/vesper-dynamics/bd-video) adds a
native GPUI local-movie app with system libmpv, paused open, playback,
seek, volume, audio/subtitle tracks, explicit subtitle loading, and fullscreen.
The decoder uses bounded software frames (720p); physical audio, 4K/HDR and
hardware acceleration remain open. Check and private synthetic decoding passed,
including actual subtitle/audio track discovery, seek, playback, and replacing
a movie. An isolated real nested window played a silent Vesper Dusk fixture;
the gallery contains its genuine screenshot. The staged launcher proof verified
12 desktop entries and 15 built commands, and the supervised private session
regression passed. Arch package source and live profile entries are prepared,
but no packages/image were built or installed. No actual media was touched.
The installer pin also includes the separately published Concept B icon update.

## 2026-12-29 · Separate installer development (virtual only)

[Vesper Setup](https://github.com/vesper-dynamics/vesper-setup) and
[Vesper Install](https://github.com/vesper-dynamics/bd-installer) are separate
Rust/GPUI projects. Neither has been installed on the workstation or added
to the live image.

Vesper Setup has a native eight-app selector and read-only plan with exact
source content hashes, file/dir identities, fixed destinations and modes.
An explicit confirmation is required, root Apply is refused, and files
publish without overwriting. CLI tests exercised stale/wrong plan refusal,
exact-mode staging, existing-file refusal, and rollback preserving an
unrelated collision during a transaction. The actual headless GPUI handler
flow selected, reviewed, canceled, changed selection and applied only to
a disposable prefix; real private Wayland mapping and root refusal passed.
Independent read-only review of all eight current built applications listed
67 files (including icons, desktop entries and MP3 Diags CLI helper) without
writing the disposable destination. No upgrades, uninstall, package-manager,
MIME association, service, host cache or dependency installation.

Vesper Install is development-only. Its full-disk image fixture builds an
entirely new regular 1 GiB sparse GPT disk with FAT32 ESP and Btrfs root,
using `@`, `@home`, `@log`, `@cache` and the zstd:1 policy. Actual virtual
file checks validated GPT geometry/types, FAT marker, Btrfs read-only check,
the four actual subvolumes, a real zstd-compressed extent and copied partition
byte hashes. The receipt explicitly marks the synthetic result nonbootable:
no real root filesystem, credentials, bootloader or kernel installed.
The sibling plan is review-only, with `@vesper` and separate home/log/cache,
no modification of the existing installation. No physical disk enumeration,
partitions, mounts, loop devices, host firmware, packages or privilege changes.

The future installed-system UEFI QEMU runner pins regular input files and
copies into a private disposable directory. The guest sees only the raw disk
copy and separate OVMF copy; no shared folders, host disks, KVM, network or
host firmware writes. The test-only guest reporter requires the real Vesper
identity, reviewed root/home/log/cache subvolume and EFI mount contract, and
nonce-bound getty readiness. Mock runner tests actually verify argument
boundaries, source bytes unchanged, unsafe input refusal and failed guest
readiness. QEMU is not installed on the development workstation and no
bootable installed image exists yet. Full/sibling installation and UEFI
boot remain required in a disposable VM before any hardware installation.
See [installer boundaries and virtual acceptance](docs/installers.md).

## 2026-12-29 · Launcher alignment polish

The application launcher rows now fill their actual virtual-list viewport.
The icon and action width stay fixed; long titles/descriptions truncate
instead of displacing the Preview button. The private panel smoke checked
two differently sized titles against the same right-edge border and the
refreshed real seven-entry desktop capture verified all seven button edges.
The source screenshot and generated visual gallery hero were refreshed.
Strict desktop and panel lifecycle checks passed; no host session changed.

## 2026-12-29 · Public visual introduction

The Baby Dragon integration README now opens with the actual nested Vesper
Dusk desktop and an application gallery. Public app READMEs place approved
icons, plain purpose, development status, genuine screenshots and quick
starts before the implementation detail. The library pages retain the
shared repository marks and technical documentation. The gallery includes
native desktop and terminal applications; [capture sources](docs/screenshots.md)
record exact owning commits and original images. `./scripts/gallery --check`
verifies the local images and source hashes. Refresh is explicit and requires
Pillow only for resizing. No fabricated UI, private host capture, personal
music, documents, Git data, shell history, or installed configuration was
used. Real nested captures use disposable fixture data, independent
mount/network/PID namespaces and private display/session bus. Hardware
telemetry screenshots use explicitly synthetic values.

Testing the actual native Wayland player and Rust MP3 Diags uncovered a
duplicate titlebar hover-style panic. Both consumers were fixed and verified
in actual isolated native windows, and their debug binaries were refreshed
without restarting any running app. Legacy Qt MP3 Diags keeps the original
upstream artwork and has its own real application screenshot. Existing
approved Vesper artwork and app icons remain unchanged.

The full Weft context check also exposed an over-budget theme settings source
file. Its existing tests moved mechanically into a focused module, preserving
the public API; the context index now includes the wallpaper and settings
test modules. The strict theme and Weft checks pass without weakening the
bounded context contract.

This is presentation and a narrow runtime regression fix, not a release,
hardware verification, host install, or new ISO. Daily-driver test
requirements remain in [the roadmap](ROADMAP.md#daily-driver-acceptance-gates).

## 2026-12-29 · Configurable shell and Vesper appearance

The shell's versioned `panel.json` defines named applets, ordering, pinned
catalog IDs, edge, reservation and panel/dock presentation independent of
compositor mechanics. The layout editor stages changes; saving is explicit
and checks the last reviewed file. A missing/malformed layout uses the
fallback without rewriting it. A pinned application is reviewed against
the existing catalog launch plan, never stored as a shell command.
One panel/dock presentation is active at a time. Service permissions remain
separate startup choices; moving applets does not enable privileged effects.
The isolated real panel editor verified moving and restoring applets, adding
two pinned catalog entries, changing their order, no draft writes, explicit
Save and a live bottom non-reserving dock. Clicking a pin opened an exact
argv review without a mapped application; only explicit Launch mapped the
synthetic application. A private red-to-blue icon theme switch repainted
both the actual dock pin and the already-open launcher.

The compositor's authenticated projection now carries the actual logical
work-area rectangle, mapped shell panel count and bounded panel geometries.
The supervisor no longer declares readiness based on a fixed 44px
reservation. Development and installed-native launchers supply fallback
edges/reservation rather than overriding a saved layout. The private
supervised session tested an actual centered non-reserving saved dock at the
top, a temporary bottom edge override, unchanged layout bytes, managed
application mapping and exact cleanup. Malformed layout fell back to the
reserved bottom panel, and the malformed bytes remained untouched. Existing
session recovery, GIO
default text application, tiling, launcher catalog and task lifecycle
regressions passed. The actual shell wallpaper replacement/revocation and
workspace OSD/expiry fixture also passed. The real portal frontend Settings
and reviewed FileChooser/Close regression passed at 1.25× scale.

Control Center Bundles imports a versioned local manifest and optional
verified sibling wallpaper, previews the palette, font scale and named
XDG icon theme, then commits those fields in one reviewed atomic save.
Export uses a new directory only and produces a portable image copy.
The shipped Vesper Dusk example retains the approved 16:9 artwork
byte-for-byte; use Preview Vesper Dusk in Control Center, then Apply.
The sample resolves to the stable checkout or installed asset, not a
disposable application staging directory. An imported external wallpaper
must remain available at its reviewed identity; no font/icon installation
or arbitrary code. The fixed system font family and working live scale
are distinct from future selectable families. Named installed icon
themes use the existing fallback when absent. Existing application icons
are preserved.

Independent actual native GPUI windows repainted after both ordinary
palette/scale changes and a single atomic bundle commit. All bd-gui,
bd-theme and bd-settings strict checks passed, including actual private
Control Center preview/apply/export and stale refusal. Eleven app/framework
Cargo consumer checks and split-package staging tests passed. No package,
ISO, host settings or host display was altered. See
[the shell composition decision](docs/decisions/0005-shell-composition.md).

## 2026-12-29 · Changeable workspace layout and overview

Optional per-workspace automatic grid tiling, floating by default. The pure
named layout policy is separated from client lifecycle, scene, input and
control mechanics; it uses the logical work area, bounded eligible windows
and client size constraints. If no matching cell fits, the overflow remains
explicitly floating/manual; no silent minimize. Manual floating geometry is
retained. Tiled content is clipped to the assigned slot during late or
nonconforming resizes; popups remain outside as needed. Snapshot separates
assigned and committed geometry, workspace membership, placement and tiling.
The authenticated control can deliberately set workspace tiling, move the
exact stable window ID, activate, or switch. New fixed chords are
Super+Shift+W (overview, cooperating shell) and Super+Shift+T (toggle active
workspace); existing configurable Super+W/T are not reserved retroactively.
The Control Center schema/fixture and real validator agree.

The pure shell projection joins live titles by identifier and displays four
workspace cards with normalized window geometry (not screenshots), tiling
state and explicit focus/switch/move/toggle actions. Overview is a private
cooperating overlay, dismissible by Escape, keyboard navigation and panel
control. Focus restoration observes actual mapped available windows and does
not acquire keyboard during lock/active grabs. This is not a production lock
or a new privileged protocol. See [workspace architecture decision](docs/decisions/0004-workspace-policy.md).

Real private nested supervised Files and Vesper Edit integration verified two
committed client geometries do not overlap; floating default, exact
authorization refusal and stale ID rejection, reflow after moving to a
separate workspace, independent toggles, minimize/restore and return to
floating all passed. Independent compositor SHM clients tested exact
committed tiles and original floating geometry restoration including rapid
toggles. Independent real XWayland client matched tile configure sizes and
restored floating placement, kept occupied X sockets intact, and verified X
focus, minimize and foreign-handle closure. Compositor final default 53 and
DRM 58 tests passed; existing real 1.25× scale/crop and panel/fullscreen layer
regression passed. Actual virtual
input overview/tiling, Escape and Tab/Enter dismissal, UI-driven tiling,
select/move across cards, focus hidden-workspace window and switch/close
were exercised in fresh private namespaces. Desktop final 37 tests and the
visual schematic were verified; final joined supervisor, 11-entry actual
launcher/task lifecycle, and real 1.25× portal Settings/FileChooser regression
passed. No host screen content or pixels captured
by overview. The shell owns no independent layout logic. No host Plasma changes. Workspace choices remain session-local;
dynamic workspaces, stacked/tabbed windows, more layout policies and native
multi-output rendering are separate followups.

## 2026-12-29 · Vesper Edit

[bd-edit](../bd-edit/README.md) is the standalone native text/source editor,
separate from the Synweft collaborative workspace. Shared bd-editor sessions
and bd-gui DocumentField provide native input, undo/history, explicit selection
and replacement, Code/Vim/Helix bindings, scaled gutter/monospace source and
theme-role lexical highlighting. Project tree and Quick Open use bd-search;
explicit bounded project search, literal find/replace, multi-tab and split
views, dirty guards, exact atomic Save and new-file recovery copy work. The
Git projection uses bd-git read-only status and current worktree coordinates,
with disk markers withheld for modified buffers.

Five editor domain tests and strict build/docs/headless checks passed, including
UTF-8 search, actual synthetic Git status/gutter, stale disk refusal, LF/CRLF,
no-clobber and recovery copy. Actual private nested editor screenshot inspected
both split views and readable virtual tree/source highlighting. Shared
bd-gui checks (including actual modal/gutter geometry at 100% and 150%) and
private AT-SPI smoke passed; bd-notes and Synweft consumer checks passed.

Vesper-specific desktop MIME defaults for common text/source/config types
are staged with the entry and icon. Private GIO queries for text/plain and
text/rust resolve Edit; the actual supervised session opened a synthetic text
file via GIO into a managed Vesper Edit window alongside Files and reaped the
owned processes on logout, leaving the file unchanged. No host association
changes or installations. The development Arch/live package source includes
Edit, but packages/ISO are not rebuilt or released. User-provided Concept B
raster artwork is retained, and the matching editor install stage copies it.

Physical native chooser selection, IME/screen-reader interaction, full syntax
grammar and language-server integration, large-file behavior and native
application-aware logout remain verification/development work.

## 2026-12-29 · Vesper Linux and session completeness

The distribution is named **Vesper Linux**; Baby Dragon remains the desktop,
applications and shared libraries. The development live profile has its own
`os-release`, boot menu labels and image name; bd-fetch recognizes `ID=vesper`
with a matching variation of the Baby Dragon text mark. This changes source
and synthetic staged profile only, not the host identity, an ISO or release.

Run `./scripts/session-desktop` with built sibling binaries for the supervised
nested desktop. The real isolated virtual smoke verified an actual Files
window stays open at the same PID through one panel crash recovery, clean
logout and exact owned-child reap, no implicit restore on the next start,
explicit in-session and startup restoration, compositor crash checkpoint,
1.25× scale and XKB profile on startup, and unrelated synthetic process
survival. A separate optional portal wrapper crash now stops the private
session without duplicate D-Bus service restart; exact helper pidfds confirm
termination after its bus closes. The restricted launcher catalog required
the system portal helpers to see installed GSettings schemas separately;
they use an in-memory GSettings backend and private portal config. See
[supervised session guide](scripts/session/README.md). Only explicitly chosen
checkpoint files contain bounded app IDs, not documents, paths or argv.
Save drafts before confirmed logout; production native login and app-specific
session-save protocol remain pending.

The compositor's new input profile compiles exact XKB layouts, variants and
options; independent nested clients received US Dvorak and German keymaps,
group switch and 37 Hz/450 ms repeat. Optional native libinput acceleration
profile/speed is compiled and applied only to supported added/resumed devices,
not nested input or host settings. Control Center Input exports a reviewed
new JSON profile via headless validation, pinned directory and no clobber;
ten tests, seven headless pages and private native page rendering passed.
Use the deliberate `--input-profile /absolute/file.json` startup option.

Headless output inventory/planner supports stable device+connector identity,
independent scale in 120ths, rotation, negative origin, non-overlap, hit
and pixel transforms and hotplug reconciliation; fake sysfs smoke verifies
card renumber/removal/reappearance and controller capability discovery.
`--output-id ID` selects one native connector without relying on a card number.
The CLI commands `--list-outputs`, `--plan-output-layout PATH` and
`--list-controllers` are read-only. Runtime rendering remains single-output;
actual multi-monitor scanout/hotplug, native per-output scale and controller
routing are **not** implemented. Final default 51 and DRM 56 tests pass
(one separate optional lock probe). No physical devices opened in tests.

Files now supports home Trash recovery with no overwrite, explicit Open With
and Set Default via GIO, and reviewed UDisks2 removable-drive operations.
Actual private UDisks mock bus tests exercised mount/unmount and stale UUID
refusal; isolated GIO associations and literal path opens, synthetic Trash
restore and collision/stale refusal, and headless review/cancel passed.
Physical removable storage/authorization remain unverified.

Security: real libpam against isolated synthetic credentials and official
PolkitAgentSession installed helper proved authentication paths; the private
authority always denied authorization. The greeter verifies kernel peer
credentials before fixture framing. Private PipeWire video source delivered
two real synthetic nested frames to an independent consumer and node
revocation/denial passed. Public ScreenCast is deliberately unavailable until
trusted native consent, lock/source authorization and restricted per-app
remote exist. Secure production login, native presented lock, real policy
authorization, encrypted keyring and idle/suspend lock remain acceptance
gates. The isolated provider-level keyring test was subsequently fixed and
passed (see the latest stability checkpoint).

Shared bd-gui now has visible/focusable controls, disabled/toggled semantics
and grapheme-aware composition/cancellation. Actual private AT-SPI client
read Unicode and multiline text, moved both carets and activated a button;
disabled controls expose no activation. Fifteen shared model tests and full
foundation check passed. Full Orca speech, physical IME and mixed-direction
geometry and complete application-specific accessibility remain to verify.
Only an existing locked AccessKit version became a direct dependency; no
new dependency versions were selected. All twelve downstream GUI consumers
passed their full strict `./scripts/check` suites with regenerated one-line
lock metadata. The final joined supervised session smoke (including portal
wrapper failure) and real 1.25× portal frontend Settings/OpenFile cancel
also passed on refreshed development binaries. The map remains development-only.

## 2026-12-29 · Day-one desktop plumbing

Thirty sibling projects are pinned in the integration map; all 35 topics and 22 map tests pass.
After the new compositor and shell commits, re-ran the actual nested-suite
launcher/task lifecycle, desktop panel, default screencopy, shared live
theme, notification/tray and 1.25× portal frontend smokes successfully.

Native pointer constraints and relative-pointer are connected to the real
libinput input route. Independent private clients verified accelerated and
unaccelerated deltas, absolute suppression while locked, warp hint,
confinement, persistent/one-shot lifetimes and focus/visibility revocation.
Winit's absolute-only nested backend deliberately advertises neither
pointer extension; native device/game behavior remains physically untested.
XDG activation in both backends validates focused originating surface,
seat/input serial, bounded one-use expiry, first-map permission, and
workspace/grab restrictions. It is not an unrestricted focus-stealing API.

Idle notifier v1/v2 and idle-inhibit now have bounded subscriptions and
visible, mapped-surface inhibitor accounting (including hidden, minimized,
fully occluded and disconnected surfaces). Actual independent-client
notifications, inactivity, duplicate inhibitor and cleanup pass. v2
input-idle behavior is distinct from ordinary inhibited idle. DPMS,
suspend and automatic lock still require verified real lock presentation,
authentication and native device lifecycle; none are enabled.

Single-output nested `--scale DECIMAL` accepts 1–3× in steps of 1/120.
The actual compositor viewport/fractional-scale implementation distinguishes
logical placement/input and physical rendering/capture. Real isolated
1.25× smoke verified preferred scale 150, exact 100×75 physical crop from
80×60 logical geometry, colors/cursor, and 44 logical px panel reservation.
Layer render origins now follow the mapped layer geometry rather than
the surface bounding-box origin; fullscreen keeps its Overlay but suppresses
the Top/background panel layers. Physical native scale, multiple outputs,
scaled XWayland and asynchronous tearing presentation are not supported.

Wallpaper is a reviewed shared bd-theme preference (bounded, exact local
PNG/JPEG/WebP file identity or Default); bd-settings renders a preview and
applies explicitly. Desktop verifies the saved identity, fits the image
with dim/blur cover margins, reacts to changes, and falls back if replaced.
Private visual smoke checked real image replacement/revocation, workspace
and volume OSD bottom-center pixel placement and expiry. Default routed
volume feedback is read-only. Explicit session audio controls use checked
current default sink identity and bounded changes for deliberate hardware
keys, with post-action state confirmation in isolated mock tests; never
a silent host audio mutation. Mock exact node and serial recheck proved
unmute and 73→78% bounded volume change, ambiguous serial refusal and matching
confirmed panel/OSD feedback. The independent wpctl invocations are not
an atomic compare-and-swap across changes to the PipeWire graph.
The compositor's final strict default/DRM suite passed 41/46 unit/protocol
and two headless CLI tests each (one optional lock probe ignored), and the
desktop's final strict check passed 32 tests plus both actual private
appearance smokes. Shared theme and Settings checks passed 14 and eight
tests respectively, with six headless Settings pages and private wallpaper
selection rendering.

New [bd-portal](../bd-portal/README.md) backend and
[bd-polkit](../bd-polkit/README.md) prompt fixture are pinned. Portal
Settings and FileChooser offer bounded reviewed local choices, exact
private request ownership/cancel lifecycle, and no file writes. Real native
chooser window mapped, outsider Close denied, owner cancellation removed
the request and closed the window. The installed freedesktop frontend
passed Read/ReadAll/SettingChanged and actual OpenFile/Close through the
private shell wrapper at default and 1.25× nested scale. Use
`./scripts/nested-suite shared bottom --portal` after building the apps.
This opt-in starts a private backend, frontend and temporary permission
store; no host portal registration, chooser approval or sandbox export was
performed. ScreenCast/RemoteDesktop are not advertised without real
consent, capture and PipeWire transport.

Polkit has genuine typed mock D-Bus registration, request, cancel, timeout,
unique-authority identity and fail-closed acknowledgement, and native
private GPUI rendering. Never real password entry, helper/PAM authority
registration or privilege grant. The synthetic GNOME Keyring login-token
smoke failed before service startup at the executor's capability-dropping
restriction in that earlier run; the latest checkpoint resolves the
fixture issue. No real PAM configuration, user's keyring, credentials or
host Secret Service state was accessed. Production login/keyring, secure lock,
native power and presentation, and actual screen-sharing remain explicit
[desktop plumbing acceptance gates](docs/desktop-plumbing.md).

## 2026-12-28 · Applications, shared preferences and integration audit

Five repositories are now in the pinned suite: Viewer, Settings, Notes,
and deliberately isolated lock/greeter development fixtures. Viewer opens
images/PDFs from Files and captures an explicit new PNG from only an opt-in
Baby Dragon Wayland display; real private PNG/PDF/capture tests passed,
including no-overwrite verification. Display rotation is non-destructive;
lossless disk export, physical chooser/input and high-refresh performance
remain open. Notes uses the shared bd-editor and search, inert Markdown
preview, tags/backlinks and reviewed saves with stale-target refusal.

Control Center now applies persisted shared palettes and an 80–150% font
scale. Two independent real private GUI processes repainted with the
shared setting and document geometry scaled. Fixed app-specific labels
and terminal fonts are not universally scaled. Audio and connectivity
actions have reviewed identity checks; live service writes were not tested.
Display controls validate startup mode/rate/VRR choices, not live scanout.
The shortcut editor queries the owning compositor's headless schema and
validator, atomically saves a reviewed full config and applies it on
explicit session restart; fixed native recovery, workspace and media
bindings remain unchanged. Private CLI save/reload/stale refusal and
nested custom-keymap startup passed; physical key behavior remains open.

The lock protocol foundation proves authorized synthetic surfaces, simulated
presentation, explicit unlock and fail-closed abandonment. A real virtual
host blank-frame presentation could not be verified, so **neither nested
nor native runtime advertises a lock**. The greeter uses real bounded greetd
framing over a private mock socket only, never real accounts or credentials.
Production PAM/seat, lock-surface UI and physical presentation remain open.

The [release package guide](docs/release-packages.md) supports independent
app recipes, a complete five-app group and deterministic release-ready
tarballs with revision manifests, license notices and checksums. Five
archives from the previous eleven-package development snapshot and a
standalone Fetch build passed. After the audit, rebuilt all five current
apps from the exact 30 sibling/application revision manifest
(`0.5.0.dev.1798502001-4`); all five package archives (39 distinct owned
files) passed, with matching embedded source manifests. Staged their
deterministic Linux x86-64 tarballs and `SHA256SUMS.txt` at
`target/release-current`, all hashes passed, and extracted Fetch and
MP3 Diags CLI help entry points ran successfully. No release tag or binary
upload was made.
The expanded fourteen-package recipe includes Viewer, Settings and Notes,
with lock/greeter intentionally excluded. The [VM smoke runner](docs/live-image.md)
checks a unique guest readiness marker, with BIOS/UEFI, no disks/network,
read-only OVMF code and disposable variables; mock invocation tests pass.
No real ISO or boot was attempted.

The suite audit found focused issues rather than API rewrites: reviewed
patch directory identity and modes in bd-agent; unavailable comparisons and
literal selected paths in bd-git; unsolicited terminal control-string
payloads in bd-terminal/Weft; stale or opaque Spool discard review; racing
Player session saves; MP3 repair hardlinks and stale identity; Files and
Monitor reviewed target immutability and long Trash names; and Viewer
directory links. All core/app/frontend targeted checks passed with current
shared framework; the six-archive downstream consumer passed independently.
No host settings, running application processes or personal data were changed.

The joined `./scripts/nested-suite-smoke` test staged ten actual launcher
entries and thirteen built commands and proved discovery, preview/cancel,
explicit Files invocation, matching live foreign-toplevel application
identity, panel reservation, minimize/restore, and task disappearance when
the synthetic child exited. The first run found stale foreign handles on
app exit; explicit handle closure fixed it. This is a real private
Wayland/protocol smoke of the joined workflow, not a physical click test.
The map's virtual graphical smoke wrappers now isolate mount, network and
PID namespaces with fresh tmpfs /tmp, and retain only their own diagnostic
logs under target. Re-ran all four original nested, screencopy, live theme
sync and notifications/tray smokes successfully. The independent observer
XDG destruction and disconnection regressions passed, and a real X11
application exit under isolated XWayland closed its task exactly once.
All 28 map revisions match; 33 topics and 19 integration tests pass. All 32 repository worktrees were clean and their exact GitHub branch heads verified.
The core audit reported 225 test executions, the app audit 73 Rust tests
and one CTest, and the seven frontend/tool checks passed including their
real synthetic PTY and Bash/headless gates. The compositor final default
and DRM checks passed 26 and 31 tests with an optional lock probe ignored
in each normal run (the external probe was exercised separately).

## 2026-12-28 · Live distribution staging

The [live image profile](docs/live-image.md) extends the Arch package group
to eleven packages (Files, Monitor and Fetch included), stages a verified
revision manifest and local repository, and defines a disposable non-root
desktop login plus separate local recovery console. The profile tests use synthetic inputs; they never alter a host session.
A complete local development package build (`0.5.0.dev.1798468962-3`) passed
source SHA-256 verification, release compilation and executable checks, and
all eleven package archives passed validation (60 distinct owned files).
The actual staging command built a 73 MiB local repository/profile with
thirteen verified checksums and an independently configured official-package
trust policy. All 14 integration-map tests and 23 pinned revisions passed.
The image builder requires rootless Archiso with subordinate UID/GID support.
The actual build entry point checked all thirteen hashes, then stopped before
creating its work/output directory: the executor's `newuidmap` could not set
capabilities. No actual ISO or VM boot is verified. No host configuration or
packages were changed.

## 2026-12-28 · bd-monitor resource monitor

The [bd-monitor](../bd-monitor/README.md) native GPUI monitor supplies real
interval CPU and I/O rates, per-core histories, memory and GPU telemetry,
search/sort/process tree and explicit same-user pidfd SIGTERM review. Reuses
bd-fetch, bd-process and bd-search. Five tests passed including an owned
disposable child termination and stale identity refusal. Headless and
isolated Wayland fixture screenshot passed, with GPU cards adjacent to core
graphs. Actual aggregate sample passed without saving user process details.
Long-running performance, physical inputs and varied hardware remain.

## 2026-12-28 · bd-files folder browser

The [bd-files](../bd-files/README.md) initial native GPUI file manager
is implemented: folder-first tabs, independent split panes, fuzzy filter,
background directory and preview reads, explicit review/apply for mkdir,
rename, regular-file copy, same-volume move and home Trash. Four core
synthetic tests, formatting, Clippy, docs, real headless window and private
nested Wayland mapping/capture passed; layout column alignment was corrected
after visual inspection. Desktop entry and scalable mark verified, no host
install or personal file operations. Recursive copy, bulk rename, archive
validation, cross-volume moves/trash and manual input/accessibility tests
remain. Package bundles are unchanged during development.

## 2026-12-28 · bd-fetch system snapshot

New [bd-fetch](../bd-fetch/README.md) provides a read-only compact/detailed
Linux system report, theme-aware terminal output and stable selected-section
JSON. Nine synthetic/CLI tests, formatting, Clippy, documentation and optimized
build passed. A local full report observed CPU topology, AMD GPU VRAM and
temperatures, connected DRM output and root capacity, with no personal
identifiers or external commands. Twenty warm release JSON invocations took
a median 2.86 ms including startup (shared host; not a cross-tool benchmark).
The new project, topic and repository mark are pinned in the map; package
bundles are unchanged during development.

## 2026-12-28 · Native mode, XWayland and Arch packaging

[bd-compositor](../bd-compositor/HANDOFF.md) now supports explicit
`--mode WIDTHxHEIGHT@HZ`, opt-in `--vrr on` and `--xwayland on` for a separate
rootless X11 display. Ten default and fifteen DRM test executions, formatting
and Clippy passed. The final real X11 smoke ran inside private mount/network
namespaces and a fresh /tmp with virtual KWin; actual X11 focus, mapping,
minimize/restore, workspace switching, graceful display cleanup and preservation
of all 63 deliberately occupied high display slots passed. No actual native
hardware mode, VRR or accelerated X11/game verification. X11/Wayland mixed
clipboard and grabs, multiple outputs, HiDPI and secure lock remain work.

An early development smoke exposed Smithay's stale-PID display-lock behavior
in a shared executor namespace: it attempted the host display :0. The live
Plasma VT remained active, but its filesystem X11 socket/lock may have been
disturbed. No attempt to repair, terminate or restart the host session.
Allocation now randomly chooses only a high-number unused display, rejects
any existing filesystem/visible abstract socket or lock, and the smoke
requires its own mount and network namespaces. This is not an X11 security
sandbox.

The [Arch package guide](docs/arch-packages.md) provides eight independent
packages, one versioned group, exact Git source revisions and checksums,
and a single explicit installed text-VT launcher. Package checks exercise
reproducible Git source archives, unrelated package file ownership,
desktop metadata, ELF linkage and safe help paths. The checkout native
binary was rebuilt with both backend features; the current launcher shares
the same VT guard as the installed path. The final local `makepkg` build
(`0.5.0.dev.1798444787-2`) passed with all eight package archives,
46 distinct package-owned files, all executable linkage, source/package
checksums and local repository database verified. The final build remaps
workstation-specific source paths and refuses embedded home/build paths;
no makepkg source-path warnings remain. A desktop-file category hint
for MP3 Diags is nonfatal. Nested panel/workspace, private notifications,
real screencopy and shared-theme repaint smoke tests also passed in
separate private mount/network namespaces. The map's eleven tests and
all 20 exact revision pins passed. No pacman install or login-manager
changes were performed; package files are local development artifacts,
not a public binary release.

## 2026-12-27 · Full suite audit (n-massive)

The complete `./scripts/check --all` passed across all 20 registered
projects, including the independent consumer built from six Cargo archives.
The run reported 513 passing test executions and three existing ignored
executions (not 513 distinct tests). Added canonical repository metadata to
the six packaged manifests and reran the archive consumer without warnings.
All registered checkout pins and actual GitHub heads were reconciled; the
player, Rust MP3 Diags and legacy Qt 6 fork also passed their own checks
(the legacy core synthetic CTest, not a Windows binary test).

Repository identity: 20 distinct static marks, deterministic SVG atlas,
README local links and GitHub sibling link paths, and all seven staged XDG
desktop-entry metadata files verified. Approved app artwork and the
running user applications are unchanged. No host installation.

Isolated graphical regression: separate virtual KWin panel/window and
workspace control, notifications/tray at both edges (44 px reserved),
two actual private clients following shared theme changes, and pixel-accurate
full/cropped screencopy with optional cursor passed. The native DRM feature
check passed (13 tests) and the retained native-feature binary was rebuilt
without opening real graphics or input devices. MPRIS and authenticated
media-key handoff are tested on private sockets/buses; physical media keys
and the native seat's actual scanout/input/switch-away/switch-back and clean
exit still require deliberate testing on a spare VT. XWayland, multi-output,
HiDPI, locking and installation as an actual login-manager session remain
future work. No claim of a daily-driver or binary release.

## 2026-12-26 · GUI foundation checkpoint

[bd-gui](../bd-gui/docs/foundation.md) owns validated windows, desktop layer
and popup requests, explicit action/focus contracts and reusable native
single-line fields. Its private headless GPUI check paints two fields,
exercises composition and typing, and verifies keyboard activation and
disabled traversal. The three changed repositories (bd-gui, Synweft,
bd-mp3diags) passed their full checks; Synweft and the standalone MP3 app
consume named windows, and MP3 uses the shared input and Apply control.
No physical compositor, IME or screen reader verification in this pass.
The desktop preview is synthetic; no session is installed or changed.

## 2026-12-26 · Context budget regression

[Synweft](../synweft/HANDOFF.md) now includes or omits competing context
values together within the 2,048-byte context-label budget, reserving
room to explicitly report omitted unresolved conflicts. The headless
request regression failed on the previous cutoff and now passes.
Synweft's full `./scripts/check` passed (20 tests, one compositor test
ignored). No live model run. The map pin reflects the new revision.

## 2026-12-26 · Focused context integration

[bd-collaboration](../bd-collaboration/docs/context.md) now transports a window
or complete engine with per-window focus, preserves competing causal values
and their introducing dots, and exposes omitted coverage without erasing
retained context. Record format 2 reads legacy v1 data with unknown old
provenance. [Synweft](../synweft/HANDOFF.md) allocates consistent journal/window
scopes and shows conflicting alternatives and coverage in its local-model
context projection. Two equally named imported documents no longer collide.

The changed sibling pins (bd-collaboration, Synweft, bd-git, bd-gui and Spool)
each passed their own `./scripts/check` on n-massive. The former two have 11 and
19 passing tests respectively; Synweft's compositor-only test was ignored.
The map checks and revision comparison verify the checkout set. This was a
focused rollover of the five changed revisions, not a new full
`./scripts/check --all` or release pass. No live model, GPU/compositor or
distributed persistence test was performed. Portable engine transport still
requires the host to carry the underlying artifacts independently.

## Previous stabilization checkpoint

The evidence below is historical and does not describe the newest code in
every repository.

The stabilization pass verified `./scripts/check --all` at the new pins, including the six-archive consumer. Weft passed `./scripts/check --release` in default and standalone profiles, the synthetic release recording, and the foreground `bdprocess` and `bdshowcase` handoffs. Physical desktop input, real dialogs and live models were outside this pass.

## Synweft · One conversation per draft

Opening a draft from a relative project folder now selects its existing tab. `cargo test --locked relative_project_entries_match_open_draft_paths` reproduces the former path mismatch and checks that the explorer and the imported draft agree.

Try `(cd ../synweft && env -u DISPLAY cargo run --locked -- --project . --file README.md --repo .)` on Wayland. Open a file in Projects, select a phrase and press Ctrl+L to write in the sidebar. Ctrl+2 expands the same conversation. Return to the editor with Esc. Switch tabs with Ctrl+Tab. F11 hides the panels and tabs. Git is a closed panel showing status at launch. Ctrl+S saves the active draft to a new path. Conversations end with the session.

[Synweft](../synweft/HANDOFF.md) keeps separate journals and anchored passages in each tab. Only the example has a proposal and it still needs explicit approval on the exact revision. bd-editor provides basic Code, Vim and Helix commands. Weft indexes them under document-keys. bd-gui requests Linux client decorations and supplies labelled icon buttons, grips and panel sizing.

`./scripts/check --all` passed including the six-archive consumer after adding the Weft index entry. Synweft passed eleven headless tests. A background layer on the workstation Wayland compositor used software Vulkan with DISPLAY unset. Synthetic input exercised hit testing, marked text and note retention across tabs. Private X11 tested project browsing, tab switching, panel resizing, keymaps, sidebar input, anchored return, review, clipboard and a simulated save picker.

Run [the workstation checks](../synweft/docs/interface.md#workstation-checks) for ordinary Wayland decorations, physical input, GPU rendering, real dialogs and assistive technology. GPUI 0.3.0 includes Windows and macOS backends. Only Linux was built. Recovery, in-place saving, model access and connected peers remain open.

## Animated gallery

Run `(cd ../bd-showcase && cargo run --release --locked -- run --page Spinners)`. Space pauses all eight loops and the reflected scanner. [bd-ui](../bd-ui/HANDOFF.md) handles ASCII, monochrome trails and reduced motion. [bd-showcase](../bd-showcase/HANDOFF.md) supplies the clock. Weft’s archive notices now include the spinner credits.

`./scripts/check --all`, the release gallery PTY and both Weft release archive round trips passed. The gallery fit 42 × 12. A separate PTY probe confirmed quiet output on pause and focus loss. Check actual font coverage and motion in Kwi. The earlier release suite below refers to the preceding checkpoint.

## Previous checkpoint

- [Weft](../weft/HANDOFF.md) now states whether a settings action writes a file and which settings take effect. Every visible completion menu consumes Enter to choose. A directory stays editable until an explicit submission. There is no implicit change of directory.
- The native Kwi path hides the prompt badge while a panel has focus. A 92 → 85 → 92 column replay in libghostty-vt preserved the parked styled grid, cursor and scrollback, then restored the original prompt. Check physical resizing and scaling on the workstation.
- [bd-ui](../bd-ui/HANDOFF.md) owns activity glyphs. Weft delays the first frame, supports static and ASCII variants and stops refreshing when text takes the row. The Controls preview displayed braille normally and a stationary marker under reduced motion.
- [bd-editor](../bd-editor/HANDOFF.md) persists ordered anchors, checks conflicting origins, compares causal versions and carries positions through coordinated compaction. A late batch can be reviewed against one exact archived parent. Dense insertion p95 fell from 17.69–17.86 µs to 4.04–4.65 µs in three local runs per build. Measure other edit shapes separately.

## Verification and limits

`./scripts/check --all` passed, including 252 Rust test executions in the twelve bd projects, Weft’s debug suite and the isolated six-archive consumer. Weft’s release driver passed with libvterm and libghostty-vt, both package round trips and checksums, offline and standalone paths, scripted providers, tmux and job control. The separate synthetic recording and foreground application tests passed. No physical Kwi window, external SSH, live model or independent installation was tested in this pass.

Reviewed the map and the three changed projects’ READMEs, relevant guides, source topics and handoffs. A local scan checked relative inline file targets in 224 tracked Markdown files across the fourteen checkouts. No missing files were found. This excludes heading validation, external links and a prose review of the other ten projects.

For the next editor window, test repeated deletes, concurrent undo and slow writers. The 8,192-operation bound remains. The host must know who can still write before reclaiming history. Keep the exact archive for late work. Automatic cross-lineage reconciliation, distributed membership and a complete collaborative editor remain open.

---

## Earlier integration checkpoint · 2026-12-18

**Development only.** Keep the checkouts together in a single parent directory. The map and thirteen projects are independent local repositories on main. [revisions.toml](revisions.toml) records the sibling commits.

## What changed

- [Weft](../weft/HANDOFF.md) uses a native placement in direct Kwi, a validated frozen pane inside tmux and the previous alternate-display fallback elsewhere. [bd-ui](../bd-ui/HANDOFF.md) owns viewport import and optional rasterization. [bd-terminal](../bd-terminal/HANDOFF.md) owns placement and cleanup. Deferred job notices and exclusive mouse focus keep a picker from disturbing the prompt.
- Direct TERM or HUP during a foreground program could leave the child running. [Shutdown](../weft/docs/decisions/0025-foreground-shutdown.md) now forwards once to a verified foreground child group, reaps for up to 350 ms and restores tty settings. Programs that ignore the signal can outlive the shell. Normal job control stays with Brush.
- [bd-editor](../bd-editor/HANDOFF.md) adds optional trusted local replica checkpoints, independent restart and coordinated compaction. At 8,192 events writes stop. Freeze every writer, including silent peers, and compare histories before starting a fresh lineage. Retain the old histories for late reconciliation. No automatic reclamation, command persistence or cross-lineage merge. On a million-byte ASCII line, edit p95 fell from 1.93 ms to 158–166 µs and a 50-operation merge from 18.34 ms to 2.38–2.99 ms in local release smoke runs.

## Verified on Linux

- `./scripts/check --all` passed. All twelve bd projects completed 247 Rust test executions including doctests. Weft passed its debug checks and the independent consumer built from six archives. The map passed six tests and checked eighteen topics. `./scripts/guide --revisions` matched all thirteen siblings.
- [Weft release checks](../weft/docs/testing.md#transient-displays) passed with both VT readers. Default and standalone ran 89 and 61 Rust tests in each build mode. Both Linux archives passed round trips and SHA-256 checks. The provider TLS fixture, synthetic recording and foreground bdprocess and bdshowcase handoffs passed.
- Before modification, debug and release each passed 14 PTY cases including the five previous failures. Final debug repeated all 14 and release passed 15 with stress. All three profiles passed nested Bash, foreground stop, resume, reaping, raw child shutdown and isolated tmux. Deleting a temporary working directory did not reproduce the exit error. Explicit exit and EOF preserved expected status and canonical input.
- In Kwi 0.2.0 on a private virtual display, output remained visible behind History and Configuration. The frames before and after cancellation matched pixel for pixel, as did History before and after nested F2. The VT replay also compared styled cells, scrollback count and cursor. Default and standalone release passed OpenSSH with a loopback AsyncSSH PTY and resize.

## Next checks

Exercise physical desktop timing, font coverage, resize and a real remote host. Use `WEFT_OVERLAY=text` if graphics are disabled or terminal-native text is needed. The portable path hides earlier output until dismissal. Uncoordinated tty writers and terminal reflow can still alter the view. Live inference and independent installation were outside this run. For replicas measure dense replay, save view anchors and test recovery of offline branches at cutover. See [the recovery contract](../bd-editor/docs/replicas.md).

## Historical checkpoint · 2026-12-17

## Current integration

Local main across 13 independent projects. This map pins the exact sibling commits in revisions.toml. The original weft-rust checkout is separate and was left alone. The earlier checkpoint below is historical.

| Owner | Implemented and checked |
| --- | --- |
| [bd-ui](../bd-ui/HANDOFF.md) | Scene retains bounded panels, state and caret. Framework tests cover nesting, clipping, repeated dismissal, resize and background refresh. |
| [bd-terminal](../bd-terminal/HANDOFF.md) | The prompt lease lends a revocable DEC 1049 overlay. Tests cover partial writes, retry, stale sizes and idle output. |
| [Weft](../weft/HANDOFF.md) | History, completion, shortcuts, configuration and pickers share the temporary display. Up and Down recall stay in the editor. Unknown output remains parked. A sanitized copy of the current draft row appears below the panel when it fits. |
| [bd-editor](../bd-editor/HANDOFF.md) | Independent in-memory run replicas, causal batches, review, stable anchors and writer-specific undo. Three peers and a 240-step command oracle passed. Line peers invalidate stale proposals. |
| [bd-showcase](../bd-showcase/HANDOFF.md) | Press p on Monitor for commands while sampling continues. The million-line independent peer test is separate from the shared Editor page. |

## Verification boundary

All twelve bd checks and the isolated consumer built from six archives passed. The map's aggregate command exits nonzero for Weft. Weft's release driver passed the ordinary and standalone Rust tests, editor, help, panels, replay and packaging gates. Its debug and release PTYs timed out on shutdown_prompt, shutdown_panel and shutdown_paste. Release also timed out on suspend and stopped_guard. These cases were red before this window. The environment denied loopback and tmux socket operations. No live model, physical terminal, SSH or multiplexer result is implied.

The [libvterm replay](../weft/docs/testing.md) compared primary text, cursor and scrollback pushes after Ctrl+C and Escape with a wrapped Unicode command at the bottom after external output. Debug, release and standalone passed. The nested F2 check returned to the active history filter without another buffer switch. Alternate-screen preservation depends on terminal support. Background output from arbitrary concurrent writers and resize reflow need workstation testing.

One release smoke run at 120×32 measured p95 frame preparation at 0.194 ms for Monitor and 0.244 ms with commands open. Idle frames encoded zero rows. The short-line replica workload measured 3.09 µs edit p95 and 0.192 ms to merge 50 edits. The million-byte single line measured 2.41 ms and 18.7 ms respectively. See the owner handoffs for workload definitions and memory observations.

## Next five-hour window

1. Begin with [Weft](../weft/HANDOFF.md) and scripts/pty-test.py. Reproduce the five outstanding signal and job control cases on a host with working sockets. Verify alternate-screen teardown during shutdown and suspend before distribution. Keep Brush ownership and inherited child signal masks intact.
2. Follow [the replica guide](../bd-editor/docs/replicas.md) for long-line storage, replay cost and bounded history. The current 8,192-event lineage uses opaque in-process identities. Durable exchange and safe compaction need a separate design. Never discard referenced tombstones.
3. Run each owner's checks, refresh revisions.toml and run ./scripts/guide --revisions after local commits. Keep existing attribution trailers and protect the separate original checkout.

## Prior checkpoint

**Framework checkpoint** · [Architecture decision](docs/decisions/0002-terminal-framework.md) · [UI guide](../bd-ui/docs/framework.md) · [Editor models](../bd-editor/docs/documents.md) · [Try both applications](../bd-showcase/README.md).

**Development only.** Thirteen Rust projects and this map are independent local Git repositories. The source baseline is Weft `9ec7747`. Build from sibling checkouts. The [project index](README.md) links each source owner. Use `./scripts/guide --revisions` to check a recorded checkout.

## Evidence

| Area | Observed on Linux x86_64 with Rust 1.100.1 |
| --- | --- |
| Twelve bd projects | 226 passing Rust test executions including doctests and the list-only CLI run. Strict Clippy, locked checks and Rustdoc passed. The separate loopback TLS fixture could not bind. |
| Search | Four queries each found 3,226 matches in 100,000 synthetic rows. Single runs are smoke measurements only. |
| bdprocess | Batch, list-only build and interactive PTY checks passed, including search, resize, suspend, resume and termination. The real test covers this environment's visible namespace. |
| Weft | 89 default tests plus 61 standalone tests passed in each of debug and release. Replay ran separately. Both release archives passed extraction and checksums. |
| Shell compatibility | 60 Bash comparisons passed per profile. The two recorded Brush differences involve return traps and background wait. |
| Source discovery | 128 bounded Weft topics covering 196 source modules. The overview routes are separate and capped at 4 KiB each. |

## Reusable applications

The nine-page gallery exercises a two-pane document, timed dashboard, control palette and synthetic input. The Linux PTY covered literal paste, undo and redo, proposal review, modal input, process filtering, resize, reload and restoration. Sixteen additional headless cases covered four pages from 42 × 12 through 500 × 150. The [downstream test](scripts/downstream-test.py) compiled a separate consumer from six normalized Cargo archives. It exercised reviewed edits and a wide surface with no shell or models. Local registry patches resolve unpublished versions.

A clean source check cloned bd-cli, bd-editor, bd-search, bd-terminal, bd-theme, bd-ui, bd-process and bd-showcase into a fresh parent. All eight passed their independent checks using an empty shared target directory and the offline Cargo cache. No map or Weft checkout was present.

### Release smoke measurements

Three consecutive runs of `bdshowcase bench --format json` used 240 frames per workload at 120 × 32. The host was shared and unpinned. Numbers below are ranges across those runs, in milliseconds. The monitor and editor start with decoded synthetic input and end with a prepared frame. No terminal writes or key decoding are timed.

| Workload | p95 | p99 | Unchanged rows encoded |
| --- | --- | --- | --- |
| Original six-page full frame | 0.165–0.180 | 0.174–0.331 | Full encoding |
| Monitor with independent ticks | 0.194–0.197 | 0.195–0.257 | 0 |
| Two-pane Unicode edit | 0.144–0.145 | 0.147–0.149 | 0 |

Editor first draw including generation of one million lines took 63.7–64.6 ms. Three separate child-specific wait4 measurements of the whole benchmark peaked at 59,440–59,808 KiB RSS. The editor encoded 481 of 7,680 possible rows during 240 updates. The monitor encoded 4,722. Reproduce using the [measurement procedure](../bd-showcase/docs/architecture.md). Treat these as development observations.

## Application handoff

See [terminal applications](topics/applications.md). The release handoff test passed in both offline and standalone Weft with bdprocess and the Layout, Monitor and Editor pages of bdshowcase as foreground programs. The PTY checks exercise terminal restoration and reuse of a shell variable after exit. The [process guide](../bd-process/README.md) lists keys, scope and query examples.

## Guided questions

Read [evidence](topics/evidence.md) for a tool or context change and [submission](topics/submission.md) for review and proof. The [Weft checkpoint](../weft/HANDOFF.md) records tests and incoming compatibility changes. In the scripted PTY, the simple pipe question used 664 input bytes and a synthetic CPU/RAM question used 1,514. Each took one primary call. These measurements describe request size on fixed inputs.

Two identical live plan requests on an earlier build produced a plan once and exhausted the output cap once. The current [planning procedure](../weft/docs/decisions/0021-guided-planning.md) narrows a greeting demo to one text choice. Project plans can describe a folder and files. Rust builds the reviewed steps and checks exact content and owner execute permission together.

In two live runs on the preceding build, all 58 rows matched. Three of six primary selections and zero of six worker selections passed. The new [numbered choice protocol](../weft/docs/decisions/0023-numbered-notes.md) passed six scripted questions per role with one request each, 659–922 bytes per request. Local fallback now has its own grade. The host formats the numbers. The grader checks every row, the selected note and the intended role. Run the live presets before comparing performance. The `planning` report includes both attempts after an optional reasoning-only cutoff.

The guided session tests a separate worker probe and two opt-in file transitions. It rejects mismatched bytes, stale traces, interrupted calls and wrong model identities. A successful no-model fallback and a repeated measurement call both fail their respective inference checks.

## Historical release blockers (initial extraction)

The map checks, twelve independent bd projects and archive consumer passed. The aggregate check reported a failure in Weft alone. The Weft release driver exited nonzero. TERM at the prompt or during incomplete paste and HUP in a panel timed out in debug and release. Release suspend and the stopped-job guard also timed out. An independent minimal Tokio SIGTERM receiver previously timed out here. A direct send on a Unix socket pair returned EPERM in this environment. The separate bdprocess signalfd path passed. Local listener creation was denied, blocking the actual TLS and recording fixtures. This does not establish the cause of every failure.

The user reported successful TLS, recording, shutdown, suspend and stopped-job checks on the earlier Weft `521ced6` workstation build. A configured primary also answered the old live session. Repeat [Weft's terminal and socket checks](../weft/docs/testing.md) and [local model presets](../weft/docs/debugging.md#run-an-automated-session) on the new build before release. Live model quality on this revision, physical terminal recovery, SSH, multiplexer and independent installation remain unverified. Large documents currently use host-ordered proposals and global undo. The replicated command buffer remains bounded. Shell task modelling, large single-line edits and long-lived history need further work. Consult individual roadmaps.

No distribution, remote repositories, background monitoring or system installation are part of this checkpoint.

## Clean checkout verification at the initial extraction

Cloned all twelve committed projects into a fresh temporary parent and used a fresh build directory with the offline registry cache. Every bd project passed its independent check again. Both default and standalone Weft built and executed a simple command. The standalone help identified the correct profile. The process binary returned the discovery schema. The source index, dependency graph and contributor tests passed. The clean checkout exercise did not rerun the interactive release suite.

## 2026-12-30 · Split shell visual checkpoint

Published the four-area selectable Split profile and shared original motion primitive. The main gallery now shows real Split captures, including light/dark app browsing, bottom-input search, information pulse/history and independent media mini. `./scripts/nested-desktop shared saved --split` provides a temporary preview; existing saved preferences are not rewritten by invocation. The old presentation options remain available.

Strict GUI and desktop checks (17 and 50+7 tests), native private dark/light Split smokes, typed search/keyboard dismissal, actual synthetic MPRIS Pause, and live return to the old Panel all passed. No host install or authentication changes. This verifies the current source checkpoint, not an Arch-package or installed-session release; package pins remain to be refreshed and tested deliberately. File/math/command providers, disposable isolation, unsupported quick settings, compositor-driven motion and physical input remain follow-up work.

## 2026-12-30 · Split interaction polish
The first live review found sticky notification-bell hover and Quick Settings remaining open after an outside click. The window-level hover correction and compositor layer-shell dismissal now match the actual pointer hit and preserve the underlying click. Private Split regression exercises hover-leave and inside/outside clicks.

## 2026-12-30 · Content-first video and music

The two media applications now demonstrate the shared original media island
and action controls in bd-gui. Video uses contextual chrome in both windowed
and fullscreen views; music keeps its library clear and places transport in
three compact groups. Search and folder panels reveal on demand; an artist
filter plays matching folder tracks. No playback engine replacement.
Updated the owning repositories’ actual synthetic screenshots and refreshed
the gallery from committed sources. Shared foundation, strict app checks and
private native Wayland interaction regressions passed. Physical audio, native
hardware playback and a complete daily-driver session remain separate tests.

## 2026-12-30 · First native desktop packaging

The minimal first-use set is the native session, compositor, shell, Settings,
Files, Vesper Edit and Ember. Session/compositor/shell share a coordinated
exact version; the shell requires Settings but Settings can update on its own.
Apps can build and version separately from exact pinned source dependency
closures. Shared GUI/theme/editor libraries are compiled into their consumers.
The launcher prefers Ember when installed, with Foot as a fallback; the
explicit `--split on` option selects the new presentation. No greeter or
system settings are changed. Fix duplicate player pin, add missing Ember
archive checks and preserve old release snapshot support. The first-session
packaging instructions are in docs/arch-packages.md.

Built and verified all seven x86-64 package archives from their independent
scopes, version `0.5.0.dev.1798650833-7`. Native compositor feature checks,
Settings, Files, Vesper Edit and Ember checks passed, plus 32 map tests.
The new `scripts/smoke-first-session` extracted the actual archives only
into a private staging area and verified their payloads: nine Settings
views and the bundle flow, Files fixture, Edit fixture and Baby Dragon MIME
defaults, Ember PTY smoke, compositor schemas and launcher help. No host
installation, physical VT or actual lock/authentication was attempted.
DP-3 is detected by the native output inventory at 3440×1440. The local
signed repository still needs a signing key and explicit trust setup.
