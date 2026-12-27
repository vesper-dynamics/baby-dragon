# Application gallery · bd-showcase

Build a terminal application using the same library interfaces available to outsiders. The executable is `bdshowcase`. All data is synthetic. It needs no Weft checkout, model or daemon.

Start at `bd-showcase/src/view.rs` for the ten views, `bd-showcase/src/app.rs` for field and focus routing and `bd-showcase/src/main.rs` for CLI or terminal ownership. Work inside `bd-showcase`. Run `./scripts/check`, then `cargo run --release --locked -- preview --page Layout` or `cargo run --release --locked -- run`. Try `c` on any page.

**Preserve this.** Keep large data lazy. Never interpret paste as global shortcuts. Never persist keystrokes or sample live machine data. Generic behavior belongs in a library. Use `bd-showcase/src/tests.rs` for deterministic rendering and `bd-showcase/scripts/tui-test.py` for physical protocol transitions in a private PTY.

Run `bdshowcase run --page Spinners` to compare activity styles. Space pauses the sweep and all eight loops. Controls keeps 0 for reset and Tab for Spinners. [Gallery clocks](../../bd-showcase/src/spinners.rs) advance only with visible activity. Check `cargo test --locked gallery_animates` and the PTY driver.

See [terminal applications](applications.md) for the next step into real data and the external package exercise.

Use `bd-showcase/src/editor.rs` for two independent panes and a synthetic assistant proposal. Use `bd-showcase/src/dashboard.rs` for sample deadlines and focus by process key. Run `bdshowcase run --page Editor` or `bdshowcase run --page Monitor`. The measurement recipe lives in `bd-showcase/src/bench.rs`.

Monitor commands live in bd-showcase/src/dashboard/palette.rs. Press p, filter and dismiss while timers run. Run cargo test --locked independent_million_line_peers for replica evidence.

`bd-showcase/scripts/gui` opens the sibling native GPUI reference. Its
Interaction and Document tabs exercise the same command registry, virtual
rows, settings draft, local drag, scrollbar and bd-editor-backed multiline
editing. All data is synthetic.
