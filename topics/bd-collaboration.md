# Activity journal and movable context

Preserve scoped contributions, explicit decisions, revolving context and
origin-scoped live values. Context moves as an authorized checkpoint; a
bounded projection is not the durable state.

- Journal: [src/lib.rs](../../bd-collaboration/src/lib.rs) and [tests/journal.rs](../../bd-collaboration/tests/journal.rs).
- Context movement, conflicts and module ownership: [docs/context.md](../../bd-collaboration/docs/context.md), [tests/context_movement.rs](../../bd-collaboration/tests/context_movement.rs).
- Run `cargo test --locked --test journal --test context_movement --test store_compatibility` in bd-collaboration.

Distinguish foreign scope, missing coverage and an unknown reference. The
host supplies authorization and trusted snapshot storage; the editor owns
anchors. Check the [Synweft consumer](synweft.md) after contract changes.
