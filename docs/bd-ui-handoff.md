# Original brief · Build a general-purpose terminal toolkit

The [framework checkpoint](../HANDOFF.md) and [architecture decision](decisions/0002-terminal-framework.md) record the implementation and verification boundary. The original brief follows.

The goal is a substantial overhaul of [bd-ui](../topics/bd-ui.md) and its related crates. Make it simple for an outside Rust developer to build a full text editor or a dense, live dashboard without Weft or AI. Start from checkpoint `fbc25bb`. Follow each repository's AGENTS.md.

**Prove the design with two working examples in [bd-showcase](../topics/bd-showcase.md).** Use public APIs and synthetic data.

1. **Editor.** Show one large document in two independently scrolling panes. Support Unicode selection, wrapping, line numbers, styled spans, search, undo and redo. Editing in either pane must update both without losing the other pane's position.
2. **Dashboard.** Build a btop-style view with CPU history, memory gauges, disk and network graphs, and a sortable, searchable process table. Refresh panels independently while preserving focus and selection through resizing.

Start with tests for shared layout, focus, keyboard and mouse routing, and efficient redraw. Review the 360 × 120 canvas cap. Keep document storage behind a viewport interface. [bd-editor](../topics/bd-editor.md) currently caps its collaborative buffer at 65,536 atoms. Preserve Weft's command safeguards.

Keep terminal I/O in bd-terminal, styling in bd-theme and command parsing in bd-cli. Reuse bd-search and Ratatui. Update examples, docs and tests alongside each change. Measure input latency and redraw costs. Verify bdprocess, Weft and the [external consumer](../scripts/downstream-test.py). Compare failures with the [existing release blockers](../HANDOFF.md#release-blockers).
