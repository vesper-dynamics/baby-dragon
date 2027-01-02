# Local development

Keep sibling directories under a common parent. The outer directory is a container. This overview occupies the inner baby-dragon directory. Each Rust project has a separate Cargo root and lockfile. Rust 1.100.1, Rustfmt, Clippy, a linker and Python 3.11 or later are used on Linux x86_64.

## Work with an agent

The [development philosophy](docs/development-philosophy.md) applies across the
project family. [bd-skills](docs/bd-intelligence/skills.md) supplies the shared
working practices and task workflows. Ask for the appropriate task skill, then
describe the behavior to build or change. The [agent entry point](AGENTS.md)
explains discovery and local access. Use the project guide to find the owning
source and documentation, not to load the entire suite.

## Interface review

The [UX direction](docs/bd-ux/overview.md) describes the shared experience;
[interface verification](docs/operations/style.md#interface-verification)
provides concrete review context. For screenshot updates, see the
[gallery guide](docs/operations/screenshots.md).

## Narrow checkout

`./scripts/guide --deps bd-process` prints the checkout set, dependencies first.
`./scripts/guide --consumers bd-gui` lists direct and indirect consumers from
tracked Cargo manifests (including optional, test and platform dependencies).
It requires the full sibling checkout and does not infer runtime/IPC consumers. Full validation requires all siblings. The utility can be built without Weft, and Weft needs neither the utility nor its CLI framework. The development crates resolve their Baby Dragon dependencies through sibling checkouts.

```sh
./scripts/guide --find receipt
./scripts/guide weft
(cd ../weft && python3 scripts/context.py handoff --source)
(cd ../bd-praxis && cargo test --locked --test ledger)
```

## Check an integration

The integration check verifies document routes, project metadata, dependency order and links. The full pass runs each project's verification from its own root and builds a temporary downstream app from Cargo archives. Use Python 3.12+ for tar extraction with the data filter and populate the Cargo cache before the offline package test. The release command also runs terminal stress, suspend, standalone and packaging tests. Use disposable homes as implemented in the test drivers. Never replace a login shell for testing.

```sh
./scripts/check
./scripts/check --all
(cd ../weft && ./scripts/check --release)
./scripts/guide --revisions
```

See [working guidance](AGENTS.md) and [repository boundaries](docs/architecture.md). A revision mismatch identifies work that differs from the recorded integration checkpoint.
