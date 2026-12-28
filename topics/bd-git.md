# Local Git inspection

Inspect a trusted worktree read-only by default; exact selected-path changes are explicit.

Read `bd-git/src/lib.rs` and `bd-git/tests/worktree.rs`. Run `cargo test --locked --test worktree` in bd-git. Keep staged and on-disk counts separate. A status or unavailable comparison must remain visible; never represent it as a deletion. Reviewed writes use literal pathspecs and reject stale/incomplete comparisons. Check `synweft/src/plugins/git.rs` for the current read-only consumer.

[Review design](../../bd-git/docs/review.md) covers future structural comparisons and exact staging. Keep GUI and terminal types outside Git operations.
