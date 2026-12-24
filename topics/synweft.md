# Synweft

Trace a selected passage through conversation, editing and review.

1. Start at `synweft/src/activity.rs`. Run `cargo test --locked activity` in Synweft. Check inward anchor biases after boundary inserts, deletion and undo. Review must refuse an intervening edit.
2. Follow `synweft/src/plugins/chat.rs` to `synweft/src/plugins/review.rs`. The host prepares the decision and asks bd-editor to apply the exact proposal. A message cannot grant approval. The location can still resolve when acceptance has expired.
3. For routing, follow `synweft/src/workspace.rs` to `synweft/src/plugins/mod.rs`. The active text field uses src/input.rs for UTF-16 conversion and src/surface.rs for shaped glyph positions. Menu finds posted excerpts. Run `./scripts/check` and the [optional display test](../../synweft/README.md#verify).

Use the [ownership decision](../docs/decisions/0003-synweft.md) when crossing libraries. File imports have a separate empty journal. Run `cargo test --locked files` in Synweft. Only explicit save can publish a new path. Git worktree state is independent.

Follow `synweft/src/space.rs` for parked sessions and `synweft/src/chrome.rs` for the panels. The dock and expanded conversation share one composer per tab. Only the focused field receives native input. Check `cargo test --locked space` in Synweft and use the window test for focus, clipboard and resizing. Only keymap and appearance preferences persist.
