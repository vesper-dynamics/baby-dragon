# From a question to a small request

Trace a local question, evidence selection, context budgeting and provider access.

- The host chooses a permitted source. Inspect `weft/shell/src/inspect.rs` for local scope and deadlines. No guide grants access by itself.
- `bd-context/src/skills/inventory.rs` identifies explicit CPU, RAM and GPU questions. `bd-agent/src/grounding.rs` checks the host grants and gathers fresh observations before synthesis. A follow-up can refresh a narrow prior subject. The model cannot name a new source through its earlier prose.
- `bd-context/src/skills/diagnostics.rs` selects one direct measurement. `weft/shell/src/measure.rs` uses fixed collectors. Only counts leave the boot collector. Pinned boot investigations can include excerpts. Bare `/fix` after a missing literal read needs one explanation and no proposal.
- `bd-agent/src/routing.rs` narrows tool definitions. `bd-agent/src/chat.rs` checks each name and discards provisional prose when a round asks for tools. Direct diagnostics display measurements locally. `bd-agent/src/interpretation.rs` offers only supported notes. The optional diagnostic worker can replace the primary for this call. Other tool-free answers can stream immediately.
- `bd-context/src/select.rs` ranks recognized data shapes. `bd-context/src/compact.rs` records omissions. File evidence retains original coordinates locally.
- The worker in `bd-agent/src/worker.rs` selects references to known rows during file or journal research. Preserve deterministic fallback when the worker is absent or returns an invalid selection.
- `bd-context/src/context/chat.rs` separates task projection from ordinary dialogue and measures the escaped request. Mandatory content must fit. A token estimate cannot replace the wire-byte check.
- `bd-provider/src/transport.rs` uses separate local and external input types. The external path accepts only explicit text with approved instructions. No model is needed to test packet construction.

Cached data has a separate optional guard in `bd-context/src/scope.rs`. The caller must supply trusted task and source labels and a monotonic sample time. Weft still uses fresh observations.

Run `cargo test --locked --test packets` in bd-context. For capability changes exercise Weft's provider and replay tests. Reconstructing activities across applications is deferred.

For a local model comparison start with `weft/docs/debugging.md`. The guided preset checks primary answers, an independent worker probe and two exact demo file changes. The investigate preset checks all six sets of terminal rows and their units against the trace, including independent conversion of bytes and KiB. The planning preset isolates planning, one task question and cancellation. Inspect per-call request bytes and outcomes in the private report. Keep the raw traces local.

A numbered note selects scope, a next check or an available comparison. The report separates a correct measurement, a valid model selection and a local fallback. Use `weft/docs/decisions/0023-numbered-notes.md` to interpret a partial result. Scripted replays cannot establish live model quality.
