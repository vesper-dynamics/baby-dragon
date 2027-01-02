# Baby Dragon

<img align="right" src="assets/repo-mark.svg" width="96" height="96" alt="Baby Dragon flame">

**One environment, from the desktop to the terminal.**

Baby Dragon is an AI-native Linux computing environment for graphical and terminal work. A content-first desktop, native applications, interactive terminal tools and command-line utilities share an interaction language, appearance and domain libraries. Intelligence is designed into the environment; ordinary tools remain usable without a model or an account.

Use the complete environment or build with individual components. Each application and library is independently developed and versioned. A terminal application can use the terminal framework without the graphical framework, desktop shell or compositor; graphical applications can run on other Linux desktops. Integration does not require installing the entire suite.

[Explore the apps](#applications) · [Try the desktop](#desktop-foundations) · [UX design direction](docs/bd-ux/overview.md) · [Contribute](CONTRIBUTING.md) · [Current checkpoint](HANDOFF.md) · [Roadmap](ROADMAP.md) · [Design documentation](docs/design.md)

<!-- desktop-hero:start -->
<a href="https://github.com/vesper-dynamics/bd-desktop"><img src="assets/screenshots/desktop.png" width="960" alt="Actual nested Baby Dragon Split desktop: four quiet regions and the Apps grid with bottom input."></a>

<sub>Real nested desktop capture · Dragon appearance · Split preview · built-in wallpaper</sub>
<!-- desktop-hero:end -->

**Development preview · Linux · [MIT](LICENSE)**

The nested desktop and standalone applications are runnable today. The
native desktop runs on the development workstation; broader hardware support
and login integration remain experimental.
You can try the nested shell without replacing your current desktop or
installing a login session.

## One experience, across desktop and terminal

> The computer should feel like a place where you do things, not a machine you have to operate. The interface stays out of the way, while everything you need remains within reach.

- **One continuous surface.** Content stays central; related controls and islands emerge when useful and recede when attention returns to the work.
- **A configurable HUD.** Spaces, information, system controls, the app dock and activity islands share a coherent visual language while adapting to the person and task.
- **Consistent design.** Native windows share controls, motion, icons and semantic themes; terminal tools share responsive interaction, rendering and the same appearance. Dragon is the default black and blood-red theme.

See the [UX design](docs/bd-ux/overview.md) for the complete experience.

<!-- shell-gallery:start -->
Real shell surfaces, anchored to the controls that opened them.
<table>
<tr>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-apps-light.png" width="420" alt="Light mode"><br>
<strong>Light mode</strong><br>The Split arrangement in Material Light.
</td>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-media.png" width="420" alt="Interactive media"><br>
<strong>Interactive media</strong><br>The active media mini appears beside the centred app dock.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-search.png" width="420" alt="Search"><br>
<strong>Search</strong><br>The palette shrinks to matching apps above the input.
</td>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-notice.png" width="420" alt="Information island"><br>
<strong>Information island</strong><br>The clock briefly expands for a notification.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-calendar.png" width="420" alt="Calendar"><br>
<strong>Calendar</strong><br>The calendar opens directly below the information island.
</td>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-history.png" width="420" alt="Notification history"><br>
<strong>Notification history</strong><br>Notices remain available after the temporary pulse.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-settings.png" width="420" alt="Quick settings"><br>
<strong>Quick settings</strong><br>System controls only; unavailable devices stay unavailable.
</td>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-rest.png" width="420" alt="At rest"><br>
<strong>At rest</strong><br>The four distinct areas leave the desktop clear.
</td>
</tr>
</table>

[More captures and reproducible sources](docs/operations/screenshots.md).
<!-- shell-gallery:end -->

## Applications

<!-- application-gallery:start -->
Real screenshots of the running applications and reference frameworks, using disposable example data.
<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-ember"><img src="assets/screenshots/bd-ember.png" width="420" alt="Ember running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-ember">Ember</a></strong><br>
Native GPU-rendered terminal emulator backed by libghostty-vt.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-files"><img src="assets/screenshots/bd-files.png" width="420" alt="Baby Dragon Files running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-files">Baby Dragon Files</a></strong><br>
Folder-first file management with built-in archives.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-edit"><img src="assets/screenshots/bd-edit.png" width="420" alt="Edit running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-edit">Edit</a></strong><br>
Native text, code and Markdown editing.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-player"><img src="assets/screenshots/bd-player.png" width="420" alt="Baby Dragon Player running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-player">Baby Dragon Player</a></strong><br>
Your music, folders and queues, with contextual search and floating playback islands.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-convert"><img src="assets/screenshots/bd-convert.png" width="420" alt="Baby Dragon Convert running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-convert">Baby Dragon Convert</a></strong><br>
Convert albums to LAME MP3 V0 with tags and artwork.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-video"><img src="assets/screenshots/bd-video.png" width="420" alt="Baby Dragon Video running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-video">Baby Dragon Video</a></strong><br>
Picture-first local video with controls that disappear while watching.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-chat"><img src="assets/screenshots/bd-chat.png" width="420" alt="Baby Dragon Chat running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-chat">Baby Dragon Chat</a></strong><br>
Native conversation and collaboration.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-vcs"><img src="assets/screenshots/bd-vcs.png" width="420" alt="Baby Dragon Version Control running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-vcs">Baby Dragon Version Control</a></strong><br>
Graphical Git inspection and diffs.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-monitor"><img src="assets/screenshots/bd-monitor.png" width="420" alt="Baby Dragon Monitor running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-monitor">Baby Dragon Monitor</a></strong><br>
CPU, memory, GPU and process inspection.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-viewer"><img src="assets/screenshots/bd-viewer.png" width="420" alt="Image &amp; PDF Viewer running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-viewer">Image &amp; PDF Viewer</a></strong><br>
Browse local images and PDF documents.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-settings"><img src="assets/screenshots/bd-settings.png" width="420" alt="Control Center running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-settings">Control Center</a></strong><br>
Shared appearance and deliberate system controls.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-mp3diags"><img src="assets/screenshots/bd-mp3diags.png" width="420" alt="MP3 Diags running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-mp3diags">MP3 Diags</a></strong><br>
Diagnose MP3 files before explicitly repairing them.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/weft"><img src="assets/screenshots/weft.png" width="420" alt="Weft running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/weft">Weft</a></strong><br>
A persistent shell with optional collaboration.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/spool"><img src="assets/screenshots/spool.png" width="420" alt="Spool running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/spool">Spool</a></strong><br>
Terminal Git with inline diffs.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-fetch"><img src="assets/screenshots/bd-fetch.png" width="420" alt="bd-fetch running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-fetch">bd-fetch</a></strong><br>
Fast Linux hardware and system summaries.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-process"><img src="assets/screenshots/bd-process.png" width="420" alt="bd-process running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-process">bd-process</a></strong><br>
Live process inspection and structured output.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-showcase"><img src="assets/screenshots/bd-showcase.png" width="420" alt="Terminal showcase running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-showcase">Terminal showcase</a></strong><br>
Explore reusable terminal controls and synthetic charts.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-gui"><img src="assets/screenshots/bd-gui.png" width="420" alt="Graphical framework running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-gui">Graphical framework</a></strong><br>
Native surface, telemetry, input and component reference galleries.
</td>
</tr>
</table>

[Screenshot sources and capture notes](docs/operations/screenshots.md).
<!-- application-gallery:end -->

## Installer development

Two separate installation tools are in development. The
[app suite installer (vesper-setup)](https://github.com/vesper-dynamics/vesper-setup)
reviews a user-local selection of apps and artwork without root.
[The OS installer (bd-installer)](https://github.com/vesper-dynamics/bd-installer)
has reviewed full-disk and sibling Btrfs plans, restricted to disposable
virtual fixtures during development. The OS installer is not ready for use on physical hardware. See [installer boundaries and VM gates](docs/operations/installers.md).

## What makes it different?

- **Your desktop, your way.** Configurable panel, dock or islands, optional
  workspaces and floating or grid-tiling layouts. Appearance bundles remain
  independent of layout.
- **Useful without AI.** Edit documents, work in a terminal, manage files,
  browse images, listen to music, and inspect your computer using native
  applications. Intelligence is integrated throughout; ordinary operations remain available independently of inference.
- **Build to change.** Small independent Rust components, stable shared
  interfaces, transparent review and reproducible checks. Replace a layout
  policy or add an app without rebuilding the system's design.

The component repositories retain their own identities and dependency boundaries.
This repository is the integration map, not a monolith.

## Designed for AI-led development

The [development philosophy](docs/development-philosophy.md) explains how independent, understandable components support people and AI working together. The [architecture](docs/architecture.md) maps the system; each repository owns its implementation, contributor entry points and tests.

[bd-skills](docs/bd-intelligence/skills.md) provides a shared library of concise task workflows and development foundations. Agents discover and retrieve relevant guidance through local MCP rather than loading every development document into context. A native terminal browser makes the same collection available to people. See [contributing](CONTRIBUTING.md) for the entry point.

## Desktop foundations

[bd-desktop](https://github.com/vesper-dynamics/bd-desktop) owns the bar, islands, launcher and anchored panels, with an optional contextual activity surface and a separate synthetic attention prototype. [bd-compositor](https://github.com/vesper-dynamics/bd-compositor) supplies both isolated nested Wayland rendering and an experimental opt-in native DRM/KMS/session backend; no native greeter session is installed. Both develop independently.

### First look: nested desktop

On a Linux desktop, use the pinned Rust toolchain (1.100.1), the native
build dependencies listed by [bd-compositor](https://github.com/vesper-dynamics/bd-compositor)
and [bd-desktop](https://github.com/vesper-dynamics/bd-desktop) (see the
[Arch build dependency list](packaging/arch/PKGBUILD.in) for reference), plus Foot and
`dbus-run-session`. In a new empty workspace directory, clone just the shell and
its shared libraries:

```sh
git clone https://github.com/vesper-dynamics/baby-dragon.git
for repo in bd-theme bd-search bd-ui bd-editor bd-gui bd-collaboration bd-praxis bd-context bd-bridge bd-desktop bd-compositor; do
    git clone "https://github.com/vesper-dynamics/$repo.git"
done
cd baby-dragon
./scripts/nested-desktop
```

The launcher builds the two shell components and opens a nested window.
Close that window to exit. For the complete staged app suite, read
[Run something](#run-something) and the
[supervised session guide](scripts/session/README.md).

| Try | Current status |
| --- | --- |
| `./scripts/session-desktop` | Supervised nested desktop; explicit app restore/checkpoint and owned-process logout. See [session guide](scripts/session/README.md). |
| `./scripts/nested-desktop shared bottom` | Real desktop shell, tested in an isolated virtual Wayland host. |
| `./scripts/nested-suite shared bottom` | Make all previously built sibling apps available to the nested launcher without installing them. Optional `--portal` starts a private portal frontend/backend (Settings and FileChooser only); `--scale 1.25` requests single-output fractional scale in nested mode; `--input-profile /absolute/file.json` selects a reviewed XKB profile. |
| `./scripts/nested-suite-smoke` | Private graphical suite integration fixture (requires built apps and virtual KWin). |
| `./scripts/native-desktop --build` then `--run` from a spare text VT | Direct hardware backend compiled; real rendering, input and VT recovery still need physical verification. |
| [Compositor design](docs/bd-desktop/compositor.md) | Replaceable layout policy, authoritative compositor state and explicit shell actions. |
| [Day-one desktop plumbing](docs/operations/desktop-plumbing.md) | Protocol scope, private desktop service integration, and security/presentation acceptance gates. |
| [Experimental live image profile](docs/operations/live-image.md) | Experimental Archiso staging and VM-first boot plan; image build/boot not yet verified. |
| [Release-ready archives](docs/operations/release-packages.md) | Independent five-app PKGBUILDs, checksummed development tarballs; no automatic release. |
| [Arch split packages](docs/operations/arch-packages.md) | Build versioned packages for the native desktop and fourteen standalone apps from pinned commits; no installation required. |
| [Weft](https://github.com/vesper-dynamics/weft) · [Chat](https://github.com/vesper-dynamics/bd-chat) | Standalone shell and native conversation. |
| [Baby Dragon Player](https://github.com/vesper-dynamics/bd-player) · [MP3 Diags](https://github.com/vesper-dynamics/bd-mp3diags) | Standalone native music tools, with MPRIS in the player. |
| [Baby Dragon Video](https://github.com/vesper-dynamics/bd-video) | Native local movie playback, timeline, audio tracks and subtitles. |
| [Baby Dragon Convert](https://github.com/vesper-dynamics/bd-convert) | Local audio conversion, LAME V0, reviewed outputs and cover/tag preservation. |

## A shared visual identity

<img src="assets/suite-marks.svg" width="840" alt="Distinct Baby Dragon repository marks, shown together in the shared dark and lavender family style">

The vector marks are new navigational symbols for the component repositories.
Existing player and MP3 Diags mascot artwork stays unchanged. See [visual identity](docs/operations/visual-identity.md) for the mark palette, staging rules, and how to update the atlas.

## Interface frameworks

Build an independent graphical, terminal or command-line tool using only the
crates it needs. The shared frameworks do not require the desktop or compositor.

| Build | Start here | Running example |
| --- | --- | --- |
| Terminal application | [`bd-ui` framework guide](https://github.com/vesper-dynamics/bd-ui/blob/main/docs/framework.md) for Ratatui layouts, widgets, typed input, and incremental rendering. [`bd-terminal`](https://github.com/vesper-dynamics/bd-terminal) handles terminal I/O and screen lifecycle. | [Spool](https://github.com/vesper-dynamics/spool) for Git and inline diffs. [bd-showcase](https://github.com/vesper-dynamics/bd-showcase) for reusable widgets. |
| Command-line utility | [`bd-cli`](https://github.com/vesper-dynamics/bd-cli) for command grammar, help and structured discovery. | [bd-fetch](https://github.com/vesper-dynamics/bd-fetch) for system information. |
| Native graphical application | [`bd-gui` framework guide](https://github.com/vesper-dynamics/bd-gui#build-a-native-application) for GPUI window setup, labeled controls, panel layout, and semantic colors. The framework supplies shared controls and motion; the application owns domain actions and state. | [bd-edit](https://github.com/vesper-dynamics/bd-edit) for native document editing. |

Both frameworks use the visual roles in [`bd-theme`](https://github.com/vesper-dynamics/bd-theme). Native windows share Material Symbols Rounded, shape and density tokens, accessible focus, and header/menu primitives in bd-gui. Follow the [UX contract](docs/bd-ux/overview.md) and [review standard](docs/operations/style.md) before adding app-specific controls. Keep editing, Git, and collaboration logic in their domain crates so a terminal and a graphical app can use the same operations. Spool and bd-vcs both use [`bd-git`](https://github.com/vesper-dynamics/bd-git) for Git and in-place diffs.

## Try the independent work surfaces

Open bd-chat for conversation, bd-edit for text and Markdown, or bd-vcs for repository inspection. Use `./scripts/guide --deps NAME` for the required sibling checkouts.

## Find one place to start

The [documentation](docs/design.md) contains the design by subject. Together with [bd-skills](docs/bd-intelligence/skills.md), the project guide is the development entry point for people and AI. It returns concise routes instead of full documents; known owner names resolve directly. Run it with Python 3.11 or later:

```sh
./scripts/guide
./scripts/guide --find verification
./scripts/guide bd-editor
./scripts/guide --find applications
./scripts/guide --deps weft
./scripts/guide --consumers bd-gui
./scripts/guide --check
```

The [application index](docs/bd-apps/overview.md), [architecture](docs/architecture.md) and [operations](docs/operations/overview.md) are the starting points. Source repositories are listed by the guide and pinned in [revisions.toml](revisions.toml).

## Build your own application

Use `bd-app-design` to develop the design with an agent or `bd-app-build` to implement the agreed functionality.

Run `(cd ../bd-showcase && cargo run --release --locked)` for the [gallery](docs/bd-apps/bd-showcase.md). Press `0` from Overview to compare animated indicators and `c` on any page for sample code. Read the [small downstream program](scripts/downstream.rs) to exercise the six packaged libraries together without a shell. Run `python3 scripts/downstream-test.py` with a populated Cargo cache and Python 3.12+ to verify the packaged crates. This uses a temporary local patch for unpublished versions.

## Run something

Clone the repositories side by side from an empty parent directory.

```sh
(
    set -e
    git clone https://github.com/vesper-dynamics/baby-dragon.git
    for repo in $(baby-dragon/scripts/guide --projects) bd-player bd-mp3diags; do
        git clone "https://github.com/vesper-dynamics/$repo.git"
    done
)
cd baby-dragon
./scripts/guide --revisions
```

Use the pinned Rust compiler, a Linux linker and the locked Cargo dependencies.
For a complete staged desktop, first build the application binaries using
their README instructions; the [supervised session guide](scripts/session/README.md)
uses those built siblings and never installs them. With a populated Cargo cache add `CARGO_NET_OFFLINE=true`.

```sh
(cd ../bd-monitor && cargo run --locked --)
(cd ../bd-files && cargo run --locked --)
(cd ../bd-fetch && cargo run --release --locked -- --detail)
(cd ../bd-process && cargo run --locked --bin bdprocess -- list --sort memory --limit 5)
(cd ../bd-process && cargo run --locked --bin bdprocess -- tui)
(cd ../weft && cargo run --locked -p weft-shell --no-default-features -- --clean)
```

Read [the checkpoint](HANDOFF.md) for verification gaps, [the roadmap](ROADMAP.md) for future work or [the contributor guide](CONTRIBUTING.md) to change a project. This is a development checkpoint. A bootable distribution, greeter integration, verified daily-driver desktop and continuous activity service remain future work; the experimental desktop is runnable.

For a real nested desktop smoke test without touching the host session, run `./scripts/nested-smoke` with virtual KWin, dbus-run-session and a populated Cargo cache. It creates an isolated runtime, temporary HOME and private bus, software renders real GPUI clients, and tests panel reservation and authenticated window/workspace actions.

Experimental native session: `./scripts/native-desktop --build` compiles from Plasma without accessing devices. Log into a spare active text VT and explicitly run `./scripts/native-desktop --run` to test one connected monitor, libinput and the same desktop shell on direct KMS. Ctrl+Alt+Esc exits; Ctrl+Alt+Fn requests VT switching. Physical rendering and recovery are not yet verified; nested mode remains the default. No login manager changes or installation.

Screenshot access is deliberately opt-in: `./scripts/nested-desktop shared bottom --screencopy` or `./scripts/native-desktop --run --screencopy on` (only from a spare active text VT). The compositor exposes only its own scene. `./scripts/screencopy-smoke` tests synthetic real-client capture on a disposable virtual KWin host.

Both desktop launchers include the private Now Playing strip and compositor media-key route. bd-player publishes standard MPRIS metadata and control on its own launching session bus. Desktop entries for the launcher, Synweft, Weft and both showcase galleries can be staged explicitly using their respective repository scripts; no installation occurs by default.
