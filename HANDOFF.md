# Baby Dragon · handoff

## True now

- The desktop runs on the development workstation (one 3440×1440 screen) from a spare text
  console with `~/bd-dev session`. Real use has confirmed sound, log out, smooth
  animation and Settings growing out of quick settings.
- `~/bd-dev` updates live programs as whole, restorable sets. A failed build or
  check changes nothing. See [live updates](docs/operations/development-overlay.md).
- Synweft split into independent bd-chat and bd-vcs; Markdown preview now lives in bd-edit.
- Full-screen terminal applications share one event loop in bd-terminal. See the
  [terminal framework](docs/bd-terminal/overview.md).
- [bd-skills](docs/bd-intelligence/skills.md) supplies shared task and foundation
  skills, including focused Rust implementation and public API conventions.
  All repository entry points route through the shared AGENTS.md. The guide
  provides exact owner routes, ranked document discovery and reverse dependencies.
- Applications and libraries have independent plain versions, compatible path
  dependency requirements and locked integration revisions. See [versioning](docs/operations/style.md#independent-versioning).
- [revisions.toml](revisions.toml) records the commit of all 44 sibling
  repositories that belong together.
- `bdctl` tells people and AIs what is live, what the desktop is doing and how
  the last session ended. See [bd-bridge](../bd-bridge/README.md).
- Installed `bd-*` packages are older and serve as the fallback. Leave them alone.

## Broken or untested

- The full Split smoke times out on terminal launch/focus from Settings; the
  isolated screenshot galleries and media mini passed.

- Codex, Claude Desktop and Antigravity have bd-skills configured; the
  configured commands pass MCP discovery and retrieval. Client-session discovery
  remains to be verified for Codex and Antigravity; Claude has retrieved skills.
- No Bluetooth pairing. No screen lock until `swaylock` is installed, and it is opt-in.
- `bdctl` is proven in nested sessions, not yet on the real console.
- One monitor only. Hotplug, suspend and resume are untested.
- The installer writes test images only; no live image has been built or booted.
- The greeter, lock and polkit projects are fixtures. Log in from a text console.
- No known-good set is saved until the user runs `~/bd-dev good`.

## Next

1. Bluetooth pairing in Settings.
2. Move the remaining graphical tests to bd-testkit; its handoff lists them.
3. One shared title bar with dragging in bd-gui, replacing each app's version.
4. Checks that reject copied code, as `./scripts/check` now does for rules.
5. Screen lock and suspend in daily use, then a live image booted in a VM.

Wider plans are in the [roadmap](ROADMAP.md).
