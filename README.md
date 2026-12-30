# Baby Dragon

<img align="right" src="assets/repo-mark.svg" width="96" height="96" alt="Baby Dragon flame">

**A desktop that gets out of your way.**

Baby Dragon is the native Rust desktop and application suite for **Vesper Linux**.
A content-first workspace with a quiet, configurable bar, familiar native
applications and optional AI collaboration. Your files stay ordinary files;
your tools work without an account or a model.

[Explore the apps](#applications) · [Try the desktop](#desktop-foundations) · [UX design direction](docs/ux-design-direction.md) · [Contribute](CONTRIBUTING.md) · [Current checkpoint](HANDOFF.md) · [Roadmap](ROADMAP.md) · [Distribution design](docs/distribution.md)

<!-- desktop-hero:start -->
<a href="https://github.com/vesper-dynamics/bd-desktop"><img src="assets/screenshots/desktop.png" width="960" alt="Actual nested Baby Dragon Split desktop: four quiet regions and the Apps grid with bottom input."></a>

<sub>Real nested desktop capture · Material Dark · Split preview · Vesper Dusk wallpaper</sub>
<!-- desktop-hero:end -->

**Development preview · Linux · Rust / Wayland / GPUI · [MIT](LICENSE)**

The real nested desktop is runnable today. Native hardware and login remain
experimental; Vesper Linux is not yet a verified daily-driver distribution.
You can try the nested shell without replacing your current desktop or
installing a login session.

## One experience, from the bar to every app

> The computer should feel like a place where you do things, not a machine you have to operate. The interface stays out of the way, while everything you need remains within reach.

- **Familiar, not cluttered.** The new Split presentation puts Spaces at the
  upper left, date and notices at the top centre, system controls at the upper
  right and a centred app dock at the bottom. A separate media mini appears
  only while needed. The adaptive launcher offers a phone-like grid and focused
  search with the input at the bottom. Conventional bar, dock and islands remain
  alternatives.
- **One design language.** Neutral Material Dark and Light palettes, rounded
  Material Symbols, consistent shape, spacing and focus states. Personal
  Vesper themes are an independent preference. Solid, readable surfaces come
  first; a coherent optional glass treatment is the longer-term direction.
- **Content gets the space.** Compact headers, familiar left-side hamburger
  and adjacent sidebar controls, reliable window drag space, and secondary
  commands revealed only when needed. Files, Edit and Player prioritize
  everyday tasks rather than filling the window with controls.

This is the shared direction, not a separate skin. The
[design direction](docs/ux-design-direction.md) defines the behavior;
[implementation standards](docs/style.md) and the [roadmap](ROADMAP.md)
distinguish foundations from work still to do. The current nested implementation
is a development preview: not all proposed shortcuts, islands, thumbnails or
display behavior are implemented.

<!-- shell-gallery:start -->
Real shell surfaces, anchored to the controls that opened them.
<table>
<tr>
<td width="50%" valign="top">
<img src="assets/screenshots/shell-split-apps-light.png" width="420" alt="Light mode"><br>
<strong>Light mode</strong><br>The same Split palette in Material Light.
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

[More captures and reproducible sources](docs/screenshots.md).
<!-- shell-gallery:end -->

## Applications

<!-- application-gallery:start -->
Real screenshots of the running applications, using disposable example data.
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
<a href="https://github.com/vesper-dynamics/bd-edit"><img src="assets/screenshots/bd-edit.png" width="420" alt="Vesper Edit running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-edit">Vesper Edit</a></strong><br>
Native text and source editing.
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
<a href="https://github.com/vesper-dynamics/synweft"><img src="assets/screenshots/synweft.png" width="420" alt="Synweft running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/synweft">Synweft</a></strong><br>
A native workspace for human–AI collaboration.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-monitor"><img src="assets/screenshots/bd-monitor.png" width="420" alt="Baby Dragon Monitor running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-monitor">Baby Dragon Monitor</a></strong><br>
CPU, memory, GPU and process inspection.
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-viewer"><img src="assets/screenshots/bd-viewer.png" width="420" alt="Image &amp; PDF Viewer running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-viewer">Image &amp; PDF Viewer</a></strong><br>
Browse local images and PDF documents.
</td>
<td width="50%" valign="top">
<a href="https://github.com/vesper-dynamics/bd-notes"><img src="assets/screenshots/bd-notes.png" width="420" alt="Baby Dragon Notes running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-notes">Baby Dragon Notes</a></strong><br>
Plain Markdown, searchable folders and backlinks.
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
<a href="https://github.com/vesper-dynamics/bd-showcase"><img src="assets/screenshots/bd-showcase.png" width="420" alt="Showcase running with example data"></a><br>
<strong><a href="https://github.com/vesper-dynamics/bd-showcase">Showcase</a></strong><br>
Explore reusable native desktop and terminal controls.
</td>
<td width="50%" valign="top"><strong>Build your own</strong><br><a href="#interface-frameworks">Explore the shared frameworks</a> and create another native Baby Dragon application.</td>
</tr>
</table>

[Screenshot sources and capture notes](docs/screenshots.md).
<!-- application-gallery:end -->

## Installer development

Two separate tools are being developed for Vesper Linux. The
[app suite installer (vesper-setup)](https://github.com/vesper-dynamics/vesper-setup)
reviews a user-local selection of apps and artwork without root.
[The OS installer (bd-installer)](https://github.com/vesper-dynamics/bd-installer)
has reviewed full-disk and sibling Btrfs plans, restricted to disposable
virtual fixtures during development. Neither is a recommendation to
install Vesper Linux on physical hardware. See [installer boundaries and VM gates](docs/installers.md).

## What makes it different?

- **Your desktop, your way.** Configurable panel, dock or islands, optional
  workspaces and floating or grid-tiling layouts. Appearance bundles remain
  independent of layout.
- **Useful without AI.** Edit documents, work in a terminal, manage files,
  browse images, listen to music, and inspect your computer using native
  applications. Collaboration is an optional capability, not a prerequisite.
- **Build to change.** Small independent Rust components, stable shared
  interfaces, transparent review and reproducible checks. Replace a layout
  policy or add an app without rebuilding the system's design.

Vesper Linux is the developing Arch-based distribution; Baby Dragon is its
desktop, applications and shared libraries. The component repositories retain
their own identities. This repository is the integration map, not a monolith.

## Designed for AI-led development

We believe developing software with AI agents will become the default. We designed every Baby Dragon repository from the ground up for AI agents to develop and maintain. Humans set the direction, decide what behavior they want, and review changes. Agents should be able to find the owner of a behavior, read its contract, make a focused change, and verify it from the checkout.

Each repository gives contributors a narrow starting point in `AGENTS.md`, explicit interfaces, and reproducible checks. The integration map shows how to follow a behavior across repositories and records the exact sibling revisions tested together. Humans and agents use the same [contributor guide](CONTRIBUTING.md).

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
for repo in bd-theme bd-search bd-ui bd-editor bd-gui bd-collaboration bd-praxis bd-context bd-desktop bd-compositor; do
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
| [Workspace policy architecture](docs/decisions/0004-workspace-policy.md) | Replaceable layout policy, authoritative compositor state and explicit shell actions. |
| [Day-one desktop plumbing](docs/desktop-plumbing.md) | Protocol scope, private desktop service integration, and security/presentation acceptance gates. |
| [Vesper Linux live image profile](docs/live-image.md) | Experimental Archiso staging and VM-first boot plan; image build/boot not yet verified. |
| [Release-ready archives](docs/release-packages.md) | Independent five-app PKGBUILDs, checksummed development tarballs; no automatic release. |
| [Arch split packages](docs/arch-packages.md) | Build versioned packages for the native desktop and fourteen standalone apps from pinned commits; no installation required. |
| [Weft](https://github.com/vesper-dynamics/weft) · [Synweft](https://github.com/vesper-dynamics/synweft) | Standalone shell and collaborative editor. |
| [Baby Dragon Player](https://github.com/vesper-dynamics/bd-player) · [MP3 Diags](https://github.com/vesper-dynamics/bd-mp3diags) | Standalone native music tools, with MPRIS in the player. |
| [Baby Dragon Video](https://github.com/vesper-dynamics/bd-video) | Native local movie playback, timeline, audio tracks and subtitles. |
| [Baby Dragon Convert](https://github.com/vesper-dynamics/bd-convert) | Local audio conversion, LAME V0, reviewed outputs and cover/tag preservation. |

## A shared visual identity

<img src="assets/suite-marks.svg" width="840" alt="Distinct Baby Dragon repository marks, shown together in the shared dark and lavender family style">

The vector marks are new navigational symbols for the component repositories.
Existing player and MP3 Diags mascot artwork stays unchanged. See [visual identity](docs/visual-identity.md) for the mark palette, staging rules, and how to update the atlas.

## Interface frameworks

| Build | Start here | Running example |
| --- | --- | --- |
| Terminal application | [`bd-ui` framework guide](https://github.com/vesper-dynamics/bd-ui/blob/main/docs/framework.md) for Ratatui layouts, widgets, typed input, and incremental rendering. [`bd-terminal`](https://github.com/vesper-dynamics/bd-terminal) handles terminal I/O and screen lifecycle. | [Spool](https://github.com/vesper-dynamics/spool) for Git and inline diffs. [bd-showcase](https://github.com/vesper-dynamics/bd-showcase) for reusable widgets. |
| Native graphical application | [`bd-gui` framework guide](https://github.com/vesper-dynamics/bd-gui#build-a-native-application) for GPUI window setup, labeled controls, panel layout, and semantic colors. The application owns focus, actions, and transitions. | [Synweft](https://github.com/vesper-dynamics/synweft) for editor, conversation, and Git views. |

Both frameworks use the visual roles in [`bd-theme`](https://github.com/vesper-dynamics/bd-theme). Native windows share Material Symbols Rounded, shape and density tokens, accessible focus, and header/menu primitives in bd-gui. Follow the [UX contract](docs/ux-design-direction.md#11-one-product-wide-design-system) and [review standard](docs/style.md) before adding app-specific controls. Keep editing, Git, and collaboration logic in their domain crates so a terminal and a graphical app can use the same operations. Spool and Synweft both use [`bd-git`](https://github.com/vesper-dynamics/bd-git) for Git and in-place diffs.

## Try Synweft

Run `(cd ../synweft && cargo run --locked)` on a Linux desktop to try [First light](https://github.com/vesper-dynamics/synweft). A local space holds project folders and tabs. Each draft keeps its own conversation. Ctrl+2 expands the sidebar discussion and F11 focuses the editor. Select a passage, press Ctrl+L and post a local note. After editing above it, click its reference. Add `-- --project . --file README.md --repo .` to open a local draft and read Git status once. Ctrl+S saves a new copy. The [interaction guide](https://github.com/vesper-dynamics/synweft/blob/main/docs/interface.md) shows the running application.

Use `./scripts/guide --deps synweft` for the checkout list. Read [the workspace decision](docs/decisions/0003-synweft.md) for ownership and [the task route](topics/synweft.md) to trace a review through the libraries.

## Find one place to start

Run these commands from this repository with Python 3.11 or later. Each topic is a short, standalone reading guide. The guide never reads logs, calls a model or executes the commands it displays.

```sh
./scripts/guide
./scripts/guide --find verification
./scripts/guide bd-editor
./scripts/guide applications
./scripts/guide --deps weft
./scripts/guide --check
```

For a change spanning applications, read one workflow. [Shell submission](topics/submission.md) follows a proposal through human review. [Local context](topics/evidence.md) follows evidence to a model. [Command design](topics/utility.md) follows a process query to JSON. [Terminal applications](topics/applications.md) traces a live, searchable table from input to screen and back to the shell. [Project boundaries](topics/topology.md) explains the dependency direction.

## Current projects

| Repository | Responsibility | Start here |
| --- | --- | --- |
| [Synweft](https://github.com/vesper-dynamics/synweft) | Edit a local draft, discuss a passage and review an example change. | [src/workspace.rs](https://github.com/vesper-dynamics/synweft/blob/main/src/workspace.rs) |
| [Spool](https://github.com/vesper-dynamics/spool) | Navigate Git files, branches, commits and in-place inline diffs in the terminal. | [src/app.rs](https://github.com/vesper-dynamics/spool/blob/main/src/app.rs) |
| [bd-collaboration](https://github.com/vesper-dynamics/bd-collaboration) | Keep attributed messages, review decisions and transferable revolving context. | [src/lib.rs](https://github.com/vesper-dynamics/bd-collaboration/blob/main/src/lib.rs) |
| [bd-git](https://github.com/vesper-dynamics/bd-git) | Inspect an explicit Git worktree through gix. | [src/lib.rs](https://github.com/vesper-dynamics/bd-git/blob/main/src/lib.rs) |
| [bd-gui](https://github.com/vesper-dynamics/bd-gui) | Share GPUI window defaults, controls and semantic colors. | [src/lib.rs](https://github.com/vesper-dynamics/bd-gui/blob/main/src/lib.rs) |
| [bd-search](https://github.com/vesper-dynamics/bd-search) | Rank borrowed text with bounded queries and stable results. | [src/query.rs](https://github.com/vesper-dynamics/bd-search/blob/main/src/query.rs) |
| [bd-edit](https://github.com/vesper-dynamics/bd-edit) | Standalone native editor with shared documents, project navigation, search, tabs, splits and deliberate saves. | [src/view/mod.rs](https://github.com/vesper-dynamics/bd-edit/blob/main/src/view/mod.rs) |
| [bd-editor](https://github.com/vesper-dynamics/bd-editor) | Edit replicated commands and shared documents with human and assistant contributions. | [src/buffer/proposal.rs](https://github.com/vesper-dynamics/bd-editor/blob/main/src/buffer/proposal.rs) |
| [bd-praxis](https://github.com/vesper-dynamics/bd-praxis) | Track revisions, attempts and evidence for a goal. | [src/verification.rs](https://github.com/vesper-dynamics/bd-praxis/blob/main/src/verification.rs) |
| [bd-context](https://github.com/vesper-dynamics/bd-context) | Select evidence and assemble requests within explicit budgets. | [src/context/chat.rs](https://github.com/vesper-dynamics/bd-context/blob/main/src/context/chat.rs) |
| [bd-provider](https://github.com/vesper-dynamics/bd-provider) | Validate model profiles and transport local or explicit external requests. | [src/settings.rs](https://github.com/vesper-dynamics/bd-provider/blob/main/src/settings.rs) |
| [bd-agent](https://github.com/vesper-dynamics/bd-agent) | Coordinate local tool rounds, worker selection and reviewed proposals. | [src/host.rs](https://github.com/vesper-dynamics/bd-agent/blob/main/src/host.rs) |
| [bd-terminal](https://github.com/vesper-dynamics/bd-terminal) | Own a prompt or alternate screen, decode keys and restore terminal state. | [src/lib.rs](https://github.com/vesper-dynamics/bd-terminal/blob/main/src/lib.rs) |
| [bd-theme](https://github.com/vesper-dynamics/bd-theme) | Provide stable visual roles independently of the renderer. | [src/lib.rs](https://github.com/vesper-dynamics/bd-theme/blob/main/src/lib.rs) |
| [bd-ui](https://github.com/vesper-dynamics/bd-ui) | Compose applications with reusable surfaces, typed input, text views, charts and data grids. | [src/lib.rs](https://github.com/vesper-dynamics/bd-ui/blob/main/src/lib.rs) |
| [bd-cli](https://github.com/vesper-dynamics/bd-cli) | Parse verbs, validate options and supply completion, help and JSON discovery. | [src/lib.rs](https://github.com/vesper-dynamics/bd-cli/blob/main/src/lib.rs) |
| [bd-showcase](https://github.com/vesper-dynamics/bd-showcase) | Run a shared editor, live synthetic monitor and widget gallery. | [src/view.rs](https://github.com/vesper-dynamics/bd-showcase/blob/main/src/view.rs) |
| [bd-monitor](https://github.com/vesper-dynamics/bd-monitor) | Live CPU/core graphs, RAM, GPU, disk/network rates and process tree. | [src/lib.rs](https://github.com/vesper-dynamics/bd-monitor/blob/main/src/lib.rs) |
| [bd-files](https://github.com/vesper-dynamics/bd-files) | Native split-pane folder browser with tabs, filter, previews and explicit reviewed file operations. | [src/lib.rs](https://github.com/vesper-dynamics/bd-files/blob/main/src/lib.rs) |
| [bd-convert](https://github.com/vesper-dynamics/bd-convert) | Batch audio conversion to MP3, LAME V0 by default, no source writes. | [src/lib.rs](https://github.com/vesper-dynamics/bd-convert/blob/main/src/lib.rs) |
| [bd-video](https://github.com/vesper-dynamics/bd-video) | Local video playback, subtitles, tracks and explicit file selection. | [src/lib.rs](https://github.com/vesper-dynamics/bd-video/blob/main/src/lib.rs) |
| [bd-viewer](https://github.com/vesper-dynamics/bd-viewer) | Local images, PDF pages, fit/zoom/pan, EXIF and explicitly captured screenshots. | [src/lib.rs](https://github.com/vesper-dynamics/bd-viewer/blob/main/src/lib.rs) |
| [bd-settings](https://github.com/vesper-dynamics/bd-settings) | Control Center with shared appearance and reviewed service controls. | [src/lib.rs](https://github.com/vesper-dynamics/bd-settings/blob/main/src/lib.rs) |
| [bd-notes](https://github.com/vesper-dynamics/bd-notes) | Plain-folder Markdown notes, shared editor, search, tags and backlinks. | [src/lib.rs](https://github.com/vesper-dynamics/bd-notes/blob/main/src/lib.rs) |
| [bd-portal](https://github.com/vesper-dynamics/bd-portal) | Private XDG Desktop Portal Settings and native file chooser backend. | [src/lib.rs](https://github.com/vesper-dynamics/bd-portal/blob/main/src/lib.rs) |
| [bd-polkit](https://github.com/vesper-dynamics/bd-polkit) | Native Polkit prompt and mock authority protocol fixture, with no production authorization. | [src/lib.rs](https://github.com/vesper-dynamics/bd-polkit/blob/main/src/lib.rs) |
| [bd-lock](https://github.com/vesper-dynamics/bd-lock) | Development-only session-lock protocol probe; no real authentication or live lock. | [src/main.rs](https://github.com/vesper-dynamics/bd-lock/blob/main/src/main.rs) |
| [bd-greeter](https://github.com/vesper-dynamics/bd-greeter) | Native login design and isolated greetd protocol development fixture (not real authentication). | [src/lib.rs](https://github.com/vesper-dynamics/bd-greeter/blob/main/src/lib.rs) |
| [bd-fetch](https://github.com/vesper-dynamics/bd-fetch) | Fast theme-aware system and hardware snapshots, including AMD GPU telemetry and structured JSON. | [src/lib.rs](https://github.com/vesper-dynamics/bd-fetch/blob/main/src/lib.rs) |
| [bd-process](https://github.com/vesper-dynamics/bd-process) | Inspect Linux processes in a live terminal or as plain text and JSON. | [src/lib.rs](https://github.com/vesper-dynamics/bd-process/blob/main/src/lib.rs) |
| [weft](https://github.com/vesper-dynamics/weft) | Run a persistent Brush shell with a collaborative prompt and optional assistance. | [shell/src/editor/submission.rs](https://github.com/vesper-dynamics/weft/blob/main/shell/src/editor/submission.rs) |

## Build your own application

Run `(cd ../bd-showcase && cargo run --release --locked)` for the [gallery](topics/bd-showcase.md). Press `0` from Overview to compare animated indicators and `c` on any page for sample code. Read the [small downstream program](scripts/downstream.rs) to exercise the six packaged libraries together without a shell. Run `python3 scripts/downstream-test.py` with a populated Cargo cache and Python 3.12+ to verify the packaged crates. This uses a temporary local patch for unpublished versions.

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
