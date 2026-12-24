# Praxis · bd-praxis

Track revisions, attempts and evidence for a goal.

`Check::FileExact` includes final newlines and may also require owner execute permission. `Check::Executable` requires a nonempty regular file with that bit. The Weft host checks one descriptor and can repeat the full criterion with `/verify check`.

Task owns the goal, constraints, active suffix and execution ledger. The host supplies commands and results. current_receipt looks up the successful attempt for a step. unresolved includes pending, skipped and unconfirmed work. Exit zero alone never yields Verified.

Use `Task::progress` for typed per-step evidence. `Task::evidence_gap` prioritizes failures and contradictions while leaving the plan cursor in place. A later confirmation may settle a current zero-exit failed check. A superseded attempt cannot be promoted. Staging belongs to the host and creates no execution receipt.

**Preserve this.** Steps use zero-based indices. Executions use one-based numbers within one task. A superseded attempt stays in history and cannot verify reopened work. A model cannot attest evidence.

From the parent directory, open `bd-praxis/AGENTS.md`, then `bd-praxis/src/verification.rs` and `bd-praxis/tests/ledger.rs`. Check with `(cd bd-praxis && ./scripts/check)`.

**Open work.** Introduce a typed operation adapter alongside the existing shell Step. Test serialized compatibility and invalidation before adding parallel dependencies or durable storage.
