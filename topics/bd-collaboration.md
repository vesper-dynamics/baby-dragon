# Activity journal and movable context

Preserve scoped contributions, explicit decisions, revolving context and
origin-scoped live values. Context moves as an authorized checkpoint; a
bounded projection is not the durable state.

- Journal: [src/lib.rs](../../bd-collaboration/src/lib.rs) and [tests/journal.rs](../../bd-collaboration/tests/journal.rs).
- Context movement, conflicts and module ownership: [docs/context.md](../../bd-collaboration/docs/context.md), [tests/context_movement.rs](../../bd-collaboration/tests/context_movement.rs).
- Run `cargo test --locked --test journal --test context_movement --test store_compatibility` in bd-collaboration.

Distinguish foreign scope, missing coverage and an unknown reference. The
host supplies authorization and trusted snapshot storage; the editor owns
anchors. Check the [bd-chat consumer](bd-chat.md) after contract changes.

The separate [activity book](../../bd-collaboration/src/book.rs) stores typed,
compact local observations, not authored messages/decisions. Default 30-day
and 2048-row retention tracks omissions; deliberate pause/clear affects only
the book. The cooperating desktop feed and reader UI are in
[bd-desktop](../../bd-desktop/src/activity_book.rs); only catalog app labels,
workspace state and selected systemd service failure/recovery are projected.
No raw log, title, command, clipboard or URL. The explicit activity-context
command uses bd-context's bounded view; no model required. Test
`(cd bd-collaboration && ./scripts/check)` and the desktop's
`./scripts/activity-book-smoke`.
