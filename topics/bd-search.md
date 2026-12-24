# Search · bd-search

Rank borrowed text with bounded queries and stable results.

Use Query::parse once per edit. Scan borrows a stable slice, checks cancellation between rows and keeps at most N row IDs. Drop the scan on query changes. Request highlights only for the visible rows. The host bounds each row and decides which sources may be read.

**Preserve this.** Offsets refer to the original UTF-8 string. Lower cost wins, equal costs preserve input order. A similarity percentage has meaning only for an explicit threshold. Invalid input cannot broaden a query.

From the parent directory, open `bd-search/AGENTS.md`, then `bd-search/src/query.rs` and `bd-search/tests/scan.rs`. Check with `(cd bd-search && ./scripts/check)`.

**Open work.** Compare chunk sizes on long multilingual histories. Measure p95 and p99 input-to-result latency, cancellation delay and retained capacity before changing the matcher.

For a document use `bd-search/src/find.rs` with a bounded line callback. Replace the cursor when the document or query changes.
