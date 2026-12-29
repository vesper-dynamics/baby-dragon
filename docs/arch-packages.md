# Native Arch packages

Baby Dragon has an experimental single-output native session, separate from
Plasma. The Arch split-package recipe builds the compositor, shell and real
standalone applications from the exact sibling Git revisions in
[`revisions.toml`](../revisions.toml) and
[`app-revisions.toml`](../packaging/arch/app-revisions.toml).
Sibling source archives exclude working-tree edits, untracked files and local
configuration. Only the map's explicitly listed launcher/license files are
added to the archive. A SHA-256-pinned source bundle and revision manifest are generated
before building. Packages share the `baby-dragon` group and version.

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
| baby-dragon-session | Explicit native text-VT launcher and private session bus |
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

Each binary and desktop asset is owned by its respective package. Cargo dependency license declarations and available bundled notice texts are included with each app; review upstream notices before public binary redistribution. No install
hooks enable a service, edit the login manager, set a default application,
touch music, or overwrite a user configuration. The default desktop session
uses Foot; XWayland needs `xorg-xwayland` if you request it. Optional system
status integrations use the already-running services on the machine when
available. The session bus remains isolated.

## Deliberate install or upgrade

After reviewing the generated archives, install them with pacman only if you
choose to. From the dedicated build directory:

```sh
sudo pacman -U ./*.pkg.tar.zst
```

For only the native desktop, select the session, shell and compositor packages
from the **same** snapshot. The session package pins both dependencies to its
own version. For a local package repository, optionally generate a database
with `repo-add baby-dragon.db.tar.zst ./*.pkg.tar.zst`; this creates files only,
not a pacman configuration. Package version reflects the newest source commit
timestamp, with a packaging revision for recipe-only updates. Rebuild from a
new snapshot for upgrades; never mix compositor and shell package versions.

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
terminal, SSH, or a non-foreground text VT. It does **not** install an SDDM,
Plasma Login or greetd entry: native rendering/input and safe VT recovery
still need deliberate physical validation before integrating a greeter.

1. Switch to a spare VT (e.g. Ctrl+Alt+F3), log in normally.
2. Run `baby-dragon-session`, or explicitly request advertised hardware options:
   `baby-dragon-session --connector DP-3 --mode 3440x1440@144 --xwayland on`.
3. Use Ctrl+Alt+Esc to exit; Ctrl+Alt+F2 to return to the existing Plasma session.
   Adaptive sync is explicitly opt-in with `--vrr on` on supported hardware.
   Screenshots remain opt-in with `--screencopy on`.

The checkout `./scripts/native-desktop --run` uses the same launcher path.
Display options are startup choices, not persistent host settings. The
native backend can reject a requested display mode or unsupported VRR rather
than guessing. A safe initial test should omit optional choices. XWayland
does not promise Steam, Proton, or every X11 protocol is ready.

## Removal

If you have installed the complete seventeen-package development set and want to remove them, exit the
native session before running:

```sh
sudo pacman -R baby-dragon-session bd-compositor bd-desktop weft synweft spool bd-player bd-mp3diags bd-files bd-monitor bd-fetch bd-viewer bd-settings bd-notes bd-edit bd-video bd-convert
```

Omit any package you did not install or want to keep. This removes only
package-owned files, leaves ordinary system dependencies installed, and
does not delete user files or shared Baby Dragon settings.
