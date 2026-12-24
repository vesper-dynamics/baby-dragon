# A standalone utility

Follow a command from option parsing to typed results and presentation.

Try `bdprocess list --sort memory --limit 5 --format json` after building the utility. The repository is bd-process, Rust imports use bd_process and the executable has no hyphen. Keep these layers separate.

1. `bd-process/src/main.rs` declares the verb and available arguments. `bd-cli/src/lib.rs` generates help and machine-readable discovery from the same declarations. Try `bdprocess --describe` without inspecting the machine.
2. Domain validation rejects invalid limits and search expressions before enumeration. `bd-process/src/lib.rs` samples one bounded Linux status record per visible process. A vanished record increments skipped. A missing RSS stays unknown.
3. The CLI renders plain rows or JSON. Diagnostics go to stderr. Error status 2 means usage and 1 means an operational failure.

Run `cargo test --locked --test cli` in bd-process. Compare the library and binary before extending the schema. Weft still uses its earlier CPU and memory observer. Neither tool invokes the other.

The optional `tui` verb is interactive and keeps stdout empty. `bdprocess list` remains the batch entry point. See [terminal applications](applications.md) for the event loop and handoff.

Use `bdprocess --schema` for the row contract, `--capabilities` for verbs and `--examples` for recipes. Use JSON for coverage and JSON Lines for individual records. The interactive operation rejects explicit output formats. More details live in [the CLI topic](bd-cli.md).
