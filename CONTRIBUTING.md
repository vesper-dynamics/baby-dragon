# Local development

Keep sibling directories under a common parent. The outer directory is a container. This overview occupies the inner baby-dragon directory. Each Rust project has a separate Cargo root and lockfile. Rust 1.100.1, Rustfmt, Clippy, a linker and Python 3.11 or later are used on Linux x86_64.

## Work with an agent

The [AI-led development approach](README.md#designed-for-ai-led-development) applies across the project family. Give the agent a behavior to change, a concrete success condition, and the scope it may edit. Find the relevant document with `./scripts/guide --find TERM` and read the owning repository's `AGENTS.md` and `HANDOFF.md`.

Reproduce the behavior with a focused check, then read the public interface and its callers. Keep edits in the owning crate and exercise a real consumer when a shared contract changes. Record the commands and observed results so the person reviewing the change or the next agent can reproduce them.

## Review how it feels, not just how it builds

Read the [UX direction](docs/bd-ux/overview.md) and
[interface review standard](docs/operations/style.md#interface-verification)
before changing a visible behavior. Use the same bd-theme roles, bd-gui
components and familiar input conventions across apps. Controls must open
their related surfaces in place; do not hide unrelated navigation or consume
the user's drag region. Exercise a real populated window as well as the
empty state, and record actual keyboard/pointer behavior. Keep optional glass
and compositor-dependent enhancements separate from the solid baseline.

After review, capture the owning app on a disposable nested display with
synthetic data, commit its screenshot, then refresh the main
[gallery](docs/operations/screenshots.md). Never capture the host display, actual
documents or personal media.

## Narrow checkout

`./scripts/guide --deps bd-process` prints the manifests needed in this layout, dependencies first. Full validation requires all siblings. The utility can be built without Weft, and Weft needs neither the utility nor its CLI framework. The development crates resolve their Baby Dragon dependencies through sibling checkouts.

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

See [working rules](AGENTS.md), [style](docs/operations/style.md) and [repository boundaries](docs/architecture.md). When coordinating a change, land dependencies first, verify callers and update the checkpoint last. A changed revision is a review signal. Do not reset local work to make it disappear.
