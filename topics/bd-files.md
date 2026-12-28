# Folder browser · bd-files

Native GPUI file manager with independent tabs, split panes, filter and previews.

**Preserve this.** Read only requested folders and selected regular
files. Raw OS paths are distinct from display names. A mutation needs a
reviewed immutable Plan and explicit Apply; no overwrite or permanent deletion.
Trash is same-volume home Trash with recoverable info, including long names. Untrusted concurrent
path mutation is not a security sandbox.

Begin in `bd-files/src/lib.rs`, `bd-files/src/catalog.rs`, then
`bd-files/src/navigation.rs`, `bd-files/src/operations.rs` and
`bd-files/tests/core.rs`. The native view uses shared bd-gui controls and
bd-search. Stale background scan/preview completions are rejected. Explicitly open supported
images/PDFs via bd-viewer, passing the literal selected path, not a shell.
Run `(cd bd-files && ./scripts/check)`. Optional
`(cd bd-files && ./scripts/visual-smoke)` renders a synthetic fixture in a
private nested session, never the host.

**Open work.** Multi-selection, constrained recursive copy, bulk rename,
archive validation, drag-and-drop, volume-specific trash/restore and real
input/accessibility checks.
