# Native Arch packages

Baby Dragon has an experimental single-output native session, separate from
Plasma. The Arch split-package recipe builds the compositor, shell and real
standalone applications from the exact sibling Git revisions in
[`revisions.toml`](../revisions.toml) and
[`app-revisions.toml`](../packaging/arch/app-revisions.toml).
Sibling source archives exclude working-tree edits, untracked files and local
configuration. Only the map's explicitly listed launcher/license files are
added to the archive. A SHA-256-pinned source bundle and revision manifest are generated
before building. Packages share the `baby-dragon` group. A complete snapshot shares one
version; independent builds use only the selected app's pinned Cargo source
dependency closure. The session, compositor and shell remain a matched set.

## First installed desktop: independent versioning

Keep Plasma, its login manager, and the current system unchanged while
building. The separately selectable experimental session entry is owned by
baby-dragon-session; it never changes the default login session. The minimal set comprises seven packages: baby-dragon-session,
bd-compositor, bd-desktop, bd-settings, bd-files, bd-edit and bd-ember.
Settings is an ordinary required dependency of bd-desktop, **not** pinned to
the shell's exact package version. Shared Rust libraries such as bd-gui,
bd-theme and bd-editor are linked into each consumer; their exact source
revisions travel in that consumer's manifest. A shared library change means
rebuilding affected apps, not installing a separate runtime GUI library.

From this checkout, generate a fresh scoped build directory for each:

```sh
base=target/first-session-$(date +%s)
mkdir -p "$base"
./scripts/package-arch --session "$base/session"
for app in bd-settings bd-files bd-edit bd-ember; do
    ./scripts/package-arch --app "$app" "$base/$app"
done
(cd "$base/session" && makepkg)
for app in bd-settings bd-files bd-edit bd-ember; do
    (cd "$base/$app" && makepkg)
done
./scripts/smoke-first-session "$base"
```

The smoke checks package ownership and metadata, then exercises the exact
payloads in private XDG directories, before installing.

Keep the app directories separate. The package version is the development
baseline `0.5.0.dev.<newest-relevant-commit-time>` plus the packaging revision;
an unrelated app commit does not bump that source closure. Actual crate
versions remain independently managed; future stable releases can use
reviewed per-project semantic tags. Coordinate any incompatible shared settings
schema changes, but do not require lockstep Settings package versions. This does not change source API versions.
The first snapshot should not be advertised as stable. Use the private
n-local repository for reviewed signed packages, and keep older archives
available for a deliberate rollback. Do not silently sync or install system
packages during the build.

## Build without installing

Use a regular user on an up-to-date Arch x86-64 machine with the sibling repositories
at the recorded revisions available locally. Review the build dependencies in
[`PKGBUILD.in`](../packaging/arch/PKGBUILD.in). Makepkg requires the normal Arch
`base-devel` tools. Install any missing dependencies yourself if desired.
Rustup's **1.100.1** toolchain must already be installed; the build checks rather
than silently provisioning it. A Vulkan driver appropriate for the GPU is
required by the native GPUI apps.

From the Baby Dragon map repository:

```sh
./scripts/package-arch target/arch-local
cd target/arch-local
makepkg --printsrcinfo
makepkg --verifysource
makepkg
cd ../..
./scripts/check-arch-packages target/arch-local
```

Pick a new output directory for each snapshot. Makepkg fetches locked Cargo
dependencies during prepare and builds offline with the pinned toolchain; workstation-specific source paths are remapped and checked before packaging; it
does not register a session or install anything on the host. Do not add
`--install` or `--syncdeps` if you only want to build. The actual
`*.pkg.tar.zst` files are ordinary independent pacman packages:

| Package | Purpose |
| --- | --- |
| baby-dragon-session | Native text-VT and experimental login entry, private session bus |
| bd-compositor | Nested + DRM/KMS compositor with optional XWayland |
| bd-desktop | Desktop shell, panel, notifications and launcher |
| weft | Interactive shell |
| synweft | Collaborative editor |
| spool | Terminal Git interface |
| bd-player | Native music player with MPRIS |
| bd-video | Native local movie player (libmpv) |
| bd-convert | Native MP3 batch audio converter (FFmpeg / LAME V0) |
| bd-mp3diags | GUI and CLI diagnostics and explicit MP3 repairs |
| bd-edit | Native text and source editor, Vesper-specific MIME defaults |
| bd-files | Native file manager; optional GIO MIME associations and UDisks2 removable-drive actions |
| bd-monitor | Native system monitor |
| bd-fetch | Terminal hardware and system summary (bdfetch) |
| bd-viewer | Image and PDF viewer (optional Poppler) |
| bd-settings | Control Center and reviewed service controls |
| bd-notes | Plain Markdown notebook using the shared editor |
| bd-ember | Native GPU-rendered terminal emulator |

Each binary and desktop asset is owned by its respective package. Cargo dependency license declarations and available bundled notice texts are included with each app; review upstream notices before public binary redistribution. No install
hooks enable a service, edit the login manager, set a default application,
touch music, or overwrite a user configuration. The desktop session prefers Ember when installed; Foot remains a recovery fallback; XWayland needs `xorg-xwayland` if you request it. Optional system
status integrations use the already-running services on the machine when
available. Native Quick Settings volume/mute and media volume keys are enabled
by default, with an explicit `--audio-controls off` read-only mode. The nested
preview still requires separate opt-in. The session bus remains isolated.

## Deliberate install or upgrade

After reviewing the generated archives, install them with pacman only if you
choose to. From the dedicated build directory:

```sh
sudo pacman -U ./*.pkg.tar.zst
```

For only the native desktop, select the session, shell and compositor packages
from the **same** session snapshot, plus independently built Settings. The session
package pins the two core dependencies to its own version; bd-desktop requires
bd-settings without an exact-version pin. For a local package repository, optionally generate a database
with `repo-add baby-dragon.db.tar.zst ./*.pkg.tar.zst`; this creates files only,
not a pacman configuration. Package version reflects the newest relevant source commit timestamp, with a
packaging revision for recipe-only updates. Rebuild the affected scoped package
for upgrades; never mix the compositor and shell from different session snapshots.

For the five independent app PKGBUILDs and GitHub Release-ready tarballs, see
[release packages](release-packages.md). The lock client and greeter remain
separate development fixtures, not installed or advertised as real login
components by the desktop package set. The new private portal backend and
Polkit fixture remain source-development components; no installed portal
selection, authentication service or other system integration is added.

For a disposable live image instead of an installed session, see the
[Archiso profile](live-image.md).

## Run safely

The installed command is `baby-dragon-session`. It refuses to run in a Plasma
terminal, SSH, or a non-foreground text VT. The installed package offers an
additional **Baby Dragon (experimental)** Wayland choice in the existing
login manager; selecting it does not replace Plasma or change its files.
Managed mode validates the actual caller's local active logind session and
VT before acquiring a seat. The first managed login still requires a
deliberate physical test. The existing Polkit KDE agent is reused when
installed; bd-polkit and bd-lock remain development fixtures, and the
session must not be left unattended until secure locking is verified.

1. Switch to a spare VT (e.g. Ctrl+Alt+F3), log in normally.
2. Run `baby-dragon-session --split on` for the new floating-island layout, or explicitly request advertised hardware options:
   `baby-dragon-session --connector DP-3 --mode 3440x1440@144 --xwayland on`.
3. Use Ctrl+Alt+Esc to exit; Ctrl+Alt+F2 to return to the existing Plasma session.
   Adaptive sync is explicitly opt-in with `--vrr on` on supported hardware.
   Screenshots remain opt-in with `--screencopy on`.

In the native Quick Settings session area, Log out requests normal window
close and waits for application responses before exiting; a blocked logout
can be cancelled. Restart and Shut down use normal logind policy after an
explicit confirmation. No actual power or authentication was exercised in
automated checks. A secure lock is not advertised until the native locking
boundary and trusted locker pass validation.

The checkout `./scripts/native-desktop --run` uses the same launcher path.
Display options are startup choices, not persistent host settings. The
native backend can reject a requested display mode or unsupported VRR rather
than guessing. A safe initial test should omit optional choices. XWayland
does not promise Steam, Proton, or every X11 protocol is ready.

## Removal

If you have installed the complete eighteen-package development set and want to remove them, exit the
native session before running:

```sh
sudo pacman -R baby-dragon-session bd-compositor bd-desktop weft synweft spool bd-player bd-mp3diags bd-files bd-monitor bd-fetch bd-viewer bd-settings bd-notes bd-edit bd-video bd-convert bd-ember
```

Omit any package you did not install or want to keep. This removes only
package-owned files, leaves ordinary system dependencies installed, and
does not delete user files or shared Baby Dragon settings.
