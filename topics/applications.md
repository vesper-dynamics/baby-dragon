# Build an interactive terminal application

Start with the [synthetic gallery](bd-showcase.md) for views and `bdprocess` for a live data source. The UI is optional. No Weft, model, network or privileged process access is required.

| Need | Owner and entry point |
| --- | --- |
| Name a verb, describe its effects, reject invalid combinations | `bd-cli/src/policy.rs`, used by `bd-process/src/main.rs` |
| Handle raw input, timed reads and alternate screen cleanup | `bd-terminal/src/screen.rs` and `bd-terminal/src/input.rs` |
| Route ordinary Linux signals in a single-threaded foreground app | `bd-terminal/src/signals.rs` |
| Map stable names to semantic roles and monochrome emphasis | `bd-theme/src/roles.rs` |
| Rank a bounded snapshot and keep focus over refreshes | `bd-ui/src/table.rs` and `bd-search/src/query.rs` |
| Draw clipped text, bars and highlighted matches | `bd-ui/src/canvas.rs` and `bd-process/src/tui/view.rs` |
| Split a document across independent views | [Document snapshots and reviewed edits](../../bd-editor/docs/documents.md) and [the gallery editor](../../bd-showcase/src/editor.rs) |
| Schedule panels and preserve selection through refreshes | [Application sessions](../../bd-ui/docs/framework.md) and [the monitor](../../bd-showcase/src/dashboard.rs) |
| Control when a read occurs and how a key changes state | `bd-process/src/tui/mod.rs` |

## The order matters

1. Define a typed read that can run independently of the terminal. Give scripts an explicit output format and preserve a useful exit status.
2. Return help, discovery and errors before acquiring resources. Let a separate interactive verb validate the initial query, check the terminal and own the event loop.
3. Retain one bounded snapshot. Scope search to visible fields. Give each row a key for navigation. A visual match cannot authorize an operation. Make missing values, selection and partial coverage visible without color.
4. Read events between refreshes. Route an entire paste to the active field. Never interpret its contents as shortcuts. Render only from state. Present trusted styled rows through the screen.
5. Release terminal ownership before suspension or transfer. The Linux signal guard is for a foreground application with one thread and no children. Weft manages persistent jobs and its own inline lease separately.

## Reproduce the handoff

From the overview checkout, use the standard target locations.

```sh
(cd ../bd-process && ./scripts/check && cargo build --locked --release)
(cd ../bd-showcase && ./scripts/check && cargo build --locked --release)
(cd ../weft && ./scripts/build --release --standalone && ./scripts/build --release)
python3 scripts/handoff-test.py
```

The test launches the process browser followed by the Layout, Monitor and Editor pages inside offline and standalone Weft, opens help, quits, checks the previous shell variable and child status, and verifies terminal restoration. For process-specific PTY behavior see `bd-process/scripts/tui-test.py`. For the batch contract see [utility](utility.md).

## Build outside the family

Run `python3 scripts/downstream-test.py` here. Cargo creates archives of CLI, editor, terminal, theme, search and UI with version-only dependencies. The isolated example uses temporary registry patches pointing at these unpacked archives. It checks dependency closure, parsing, theme loading, a bordered status view, a virtual terminal and an assistant edit rebased over a human insertion on a wide surface. This exercises packaging without publishing. The development manifests keep publication disabled. Use [the sample](../scripts/downstream.rs) as a minimal reference.
