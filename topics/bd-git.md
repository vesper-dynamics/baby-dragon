# Local Git inspection

Inspect a trusted worktree without changing the index.

Read `bd-git/src/lib.rs` and `bd-git/tests/worktree.rs`. Run `cargo test --locked --test worktree` in bd-git. Keep staged and on-disk counts separate. A status failure must remain visible. Check `synweft/src/plugins/git.rs` for the current read-only consumer.

[Review design](../../bd-git/docs/review.md) covers future structural comparisons and exact staging. Keep GUI and terminal types outside Git operations.
