# Terminal UI · bd-ui

Read the [framework guide](../../bd-ui/docs/framework.md) for the current application APIs.

Filter typed choices and render terminal cells in memory.

List owns a filter and a bounded ranking of up to 512 hits. Use replace_by_key when rows change order. Renderers map semantic theme roles into Ratatui cells. The caller supplies input, terminal size and actions. No terminal probe runs here.

**Preserve this.** Keep action identity separate from display text. Invalid filters disable activation. A paste cannot submit a command. Clip at complete graphemes and preserve selection in monochrome.

From the parent directory, open `bd-ui/AGENTS.md`, then `bd-ui/src/lib.rs` and `bd-ui/tests/frames.rs`. Check with `(cd bd-ui && ./scripts/check)`.

**Open work.** Benchmark rendering and filtering with large bounded snapshots. Check keyboard accessibility and crowded displays across Weft and bdprocess.

For a live snapshot read `bd-ui/src/table.rs` for focus and ranking. `bd-ui/src/canvas.rs` handles clipped columns, bars, emphasis and input tails. [Terminal applications](applications.md) shows how the host supplies time and input.

Read `bd-ui/src/layout.rs` for resizable frames, regions and virtual rows, `bd-ui/src/field.rs` for bounded grapheme editing and `bd-ui/src/components.rs` for tabs, charts, documents, toggles and dialogs. Exercise `bd-ui/tests/application.rs`. See [gallery](bd-showcase.md) for a synthetic use case and `bd-process/src/tui/view.rs` for live data.

For input start at `bd-ui/src/interaction.rs`. For persistent layout use `bd-ui/src/panes.rs`. For lifecycle and rendering see `bd-ui/src/application.rs` and `bd-ui/src/surface.rs`. Documents use `bd-ui/src/document.rs`, graphs use `bd-ui/src/chart.rs` and virtual grids use `bd-ui/src/data.rs`. Check `bd-ui/tests/framework.rs`.

For a retained stack see bd-ui/src/scene.rs and the nested dismissal case in tests/framework.rs. Deliver one event to active state. Refresh the base independently. The final surface owns damage.

For a verified, already rendered viewport use `bd-ui/src/viewport.rs`. Reject unsupported escapes and keep source controls out of the encoded frame. For an opaque image use `bd-ui/src/raster.rs` with host-supplied fonts. Exercise both with `cargo test --locked --all-features` in bd-ui and the [Weft screen checks](../../weft/docs/testing.md#transient-displays).

Use [activity frames](../../bd-ui/docs/framework.md#activity-and-progress) for an indeterminate wait. Choose `Canvas::spinner_with` for a single cell beside a label or `Canvas::scanner` for a track. The library selects glyphs and applies motion preferences. The host controls timing and cancellation. Check `bd-ui/tests/frames.rs` and Weft’s `scripts/replay-test.py`.

The no-default-features build exports standard-library-only typed commands,
shortcut binding, focus, tree, virtual rows, bounded streams, draft settings
and local drag intents. Default terminal rendering is unchanged; native GUI
consumers do not pull in Ratatui. See `bd-ui/src/command.rs` and
`bd-ui/src/model.rs`.
