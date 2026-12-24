# Local development

Keep sibling directories under a common parent. The outer directory is a container. This overview occupies the inner baby-dragon directory. Each Rust project has a separate Cargo root and lockfile. Rust 1.100.1, Rustfmt, Clippy, a linker and Python 3.11 or later are used on Linux x86_64.

## Narrow checkout

`./scripts/guide --deps bd-process` prints the manifests needed in this layout, dependencies first. Full validation requires all siblings. The utility can be built without Weft, and Weft needs neither the utility nor its CLI framework. There is no published registry or remote assumed here.

```sh
./scripts/guide --find receipt
./scripts/guide submission
(cd ../weft && python3 scripts/context.py handoff --source)
(cd ../bd-praxis && cargo test --locked --test ledger)
```

## Check an integration

The map check verifies topic budgets, registered paths, project metadata and links. The full pass runs each project's verification from its own root and builds a temporary downstream app from Cargo archives. Use Python 3.12+ for tar extraction with the data filter and populate the Cargo cache before the offline package test. The release command also runs terminal stress, suspend, standalone and packaging tests. Use disposable homes as implemented in the test drivers. Never replace a login shell for testing.

```sh
./scripts/check
./scripts/check --all
(cd ../weft && ./scripts/check --release)
./scripts/guide --revisions
```

See [working rules](AGENTS.md), [style](docs/style.md) and [repository boundaries](docs/decisions/0001-layout.md). When coordinating a change, land dependencies first, verify callers and update the checkpoint last. A changed revision is a review signal. Do not reset local work to make it disappear.
