# Command-line framework · bd-cli

Parse operation arguments and generate help and JSON discovery.

Program supplies names, operations and single-value options to a private Clap adapter. parse takes argv including the executable. Display is ready for stdout. Run requires domain validation. Usage belongs on stderr with exit code 2. Output treats a closed pipe as normal.

**Preserve this.** Help, version and discovery must never dispatch. Reject conflicting and malformed arguments before domain access. Effect declarations describe behavior and grant no authority.

From the parent directory, open `bd-cli/AGENTS.md`, then `bd-cli/src/lib.rs` and `bd-cli/tests/grammar.rs`. Check with `(cd bd-cli && ./scripts/check)`.

**Open work.** Exercise completion insertion and quoting across interactive shells. Keep custom grammar extensions and automatic discovery in sync before stabilizing the schema.

`bd-cli/src/policy.rs` adds checked integer ranges, switches, per-verb terminal requirements and literal completion. Check `bdprocess tui --help` and `bdprocess --describe` against the same declaration.

For schema, examples, man page and static shell candidates see `bd-cli/src/discovery.rs`. `bd-cli/src/records.rs` checks a batch and projects known columns only. Sensitivity metadata does not redact values. Use `bd-cli/examples/typed.rs` to explore nested commands with typed, repeated and grouped options.

The gallery checks width × height with Request::dimensions before creating a preview. See `bd-cli/tests/grammar.rs` for whole-word completion round trips.
