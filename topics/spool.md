# Spool terminal Git UI

Navigate files, branches, commits and in-place inline diffs in a `lazygit`-style terminal workspace.

Read `spool/src/app.rs` for the headless state machine, `spool/src/view.rs` for the `bd-ui` canvas renderer and `spool/src/main.rs` for the `bd-terminal` screen and signal loop. Run `./scripts/check` in spool.

All `gix` inspection, token-level in-place diffing and validated Git writes live in `bd-git` so `spool` and `synweft` share one Git engine. Keep terminal state restoration identical to `weft` and `bd-process`. Destructive discard requires explicit confirmation against a reviewed current unstaged diff; do not discard opaque or stale comparisons.

The Git actions menu is in `spool/src/workflow.rs`. Typed local/remote operations, resolved targets and review guards are in `bd-git/src/workflow/mod.rs`; Git auth and errors run in a deliberately released terminal. Normal pull is fast-forward only, normal push never forces, and a separate exact-lease rewrite requires `!`. The real PTY test uses a disposable local bare remote, never an account or network.
