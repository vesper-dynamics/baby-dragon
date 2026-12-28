# Spool terminal Git UI

Navigate files, branches, commits and in-place inline diffs in a `lazygit`-style terminal workspace.

Read `spool/src/app.rs` for the headless state machine, `spool/src/view.rs` for the `bd-ui` canvas renderer and `spool/src/main.rs` for the `bd-terminal` screen and signal loop. Run `./scripts/check` in spool.

All `gix` inspection, token-level in-place diffing and validated Git writes live in `bd-git` so `spool` and `synweft` share one Git engine. Keep terminal state restoration identical to `weft` and `bd-process`. Destructive discard requires explicit confirmation against a reviewed current unstaged diff; do not discard opaque or stale comparisons.
