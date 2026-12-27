# Collaborative editor · bd-editor

Edit a replicated text buffer and drive a line editor from host events.

Buffer stores at most 8,192 events and 65,536 atoms. Snapshot capture still walks the buffer, while cloning a snapshot shares immutable storage. AnchoredProposal stages all hunks before committing. Draft and Line add cursor, selection and review. Actor has two roles. Document identity, approval and saving belong to the host.

**Preserve this.** Keep one writer per actor per lineage. Scope operations to a document in the host. A clean document rebase never relaxes strict command revision checks. Only a human can submit a command.

From the parent directory, open `bd-editor/AGENTS.md`, then `bd-editor/src/buffer/proposal.rs` and `bd-editor/tests/buffer.rs`. Check with `(cd bd-editor && ./scripts/check)`.

**Open work.** Use the bounded RGA as an oracle for randomized delivery. Measure large deletes, undo, many writers and long-line copies alongside the `replica -- dense` insertion workload. Automatic history reclamation needs a membership and retention contract. No complete collaborative application ships here.

Use `bd-editor/src/document.rs` for a shared large document. Keep one authoritative writer in the host. Rebasing, conflict rejection and history live in `bd-editor/src/document/transaction.rs`. Test with `bd-editor/tests/document.rs`. The host must review before applying a proposal. Replicated commands retain their original limits.

For disconnected writers read [replicas](../../bd-editor/docs/replicas.md), then run cargo test --locked --all-features --test replica --test editing in bd-editor. Source ownership splits between document/replica.rs for review and anchors, replica/exchange.rs for causal validation, replica/spans.rs for run projection and peer.rs for strict command lineage.

Use `bd-editor/src/document/replica/checkpoint.rs` and `bd-editor/examples/recovery.rs` for versioned local recovery. The persistence feature is optional. Stop every writer before compacting. Confirm equal histories and retain old checkpoints until everyone joins the new lineage. An unseen offline writer cannot be inferred from the log. Retire pending proposals at cutover. Use `checkpoint_with_anchors` to save a view and `compact_with_anchors` to carry its gaps into the next lineage. Compare `version()` for causal equality. In `replica/cutover.rs`, `review_late` projects a batch on the exact archived parent and returns a three-way comparison. The host chooses a resolution and records which changes it accepted.

For command completion, `src/engine.rs` consumes Enter while a menu is visible. Only a separate submission reaches the host. Test with `cargo test --locked --test editing` and Weft’s `scripts/editor-test.py`.

For document modes open `bd-editor/src/document/bindings.rs` and run `cargo test --locked --lib bindings` in bd-editor. Hosts apply a command against the same snapshot and keep normal mode local to the document. See `synweft/src/keys.rs` for register and clipboard handling.

`bd-editor/src/document/session.rs` supplies a bounded multiline native
editing session over the same indexed document, with UTF-16 range translation,
temporary preedit and committed undo/redo. bd-notes should use this editor
foundation; notes own metadata and filesystem policy, not another text engine.
