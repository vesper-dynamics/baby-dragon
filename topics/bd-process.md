# Process inspection · bd-process

List visible Linux processes with explicit coverage and stable ordering.

bdprocess calls the same list function as a Rust client. Each status read is capped at 64 KiB. Query filters the kernel name. The result keeps 1–4096 rows and reports examined, matched and skipped counts. RSS is in KiB. Missing RSS sorts last. Process enumeration spans time.

**Preserve this.** Read only bounded status records. Never collect argv or environment values. A PID can be reused. Distinguish unreadable rows, no matches and unavailable memory.

From the parent directory, open `bd-process/AGENTS.md`, then `bd-process/src/lib.rs` and `bd-process/tests/cli.rs`. Check with `(cd bd-process && ./scripts/check)`.

**Open work.** Measure large-directory latency under process churn. CPU measurements need an interval and verified process identity. Do not combine independent PID samples.

For `bdprocess tui` read `bd-process/src/tui/mod.rs` and `bd-process/src/tui/view.rs`. Check `bd-process/scripts/tui-test.py` and [the two-shell handoff](applications.md). A list-only build omits the default `tui` feature.

At 56 × 15 the browser frames the summary, filter and results. At 108 columns it adds a read-only selection pane. JSON retains coverage. Table, CSV, TSV and JSON Lines project rows. Raw emits only PIDs. `bd-process/tests/cli.rs` covers discovery and both builds.

Use `bd-process/src/tui/tests.rs` to check wide frames and unchanged row encoding on synthetic inputs.
