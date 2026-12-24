# From a suggestion to a receipt

Trace a proposed shell command through review, editing, execution and verification.

1. The agent returns a typed suggestion. Only reviewed text may be staged. See `bd-agent/src/reply.rs`.
2. The editor checks draft identity and revision in `bd-editor/src/review.rs`. Anchored document rebasing is a different path. Never silently rebase a command about to execute.
3. The user submits through `weft/shell/src/editor/submission.rs`. A panel selection, paste or model reply cannot manufacture that event. The host restores terminal modes before Brush takes over.
4. The host associates the actual command and return status with one pending step in `weft/shell/src/control/plan.rs`.
5. Praxis binds proof to that attempt in `bd-praxis/src/verification.rs`. Reopening work invalidates dependent proof. Confirmation requires a separate observation. Use `Task::evidence_gap` to identify open questions without moving the cursor or rerunning a command.

From Weft run `python3 scripts/context.py handoff --source` for the bounded source slice. Run `python3 scripts/replay-test.py` for cancellation, stale edits and explicit submission.

## File review

A patch is separate from a submitted command. `bd-agent/src/patch.rs` snapshots the original file. The shell owns the approval in `weft/shell/src/control/review.rs`. An exact approval binds a canonical directory, basename and both complete byte sequences. The automated workflow uses a fixed demo transition supplied independently of the model. A model response or terminal diff never authorizes a write.
