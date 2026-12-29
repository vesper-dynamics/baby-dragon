# Folder browser · bd-files

Native GPUI file manager with independent tabs, split panes, filter and previews.

**Preserve this.** Read only requested folders and selected regular
files. Raw OS paths are distinct from display names. A mutation needs a
reviewed immutable Plan and explicit Apply; no overwrite or permanent deletion.
Trash is same-volume home Trash with recoverable info, including long names and reviewed no-clobber restoration. Untrusted concurrent
path mutation is not a security sandbox.

Begin in `bd-files/src/lib.rs`, `bd-files/src/catalog.rs`, then
`bd-files/src/navigation.rs`, `bd-files/src/operations.rs` and
`bd-files/tests/core.rs`. The native view uses shared bd-gui controls and
bd-search. Stale background scan/preview completions are rejected. Use the explicit Viewer
action for images/PDFs; ordinary activation follows GIO MIME defaults. Open With
and Set Default are separate reviewed choices. UDisks2 drive requests are
explicit and revalidate unique bus owner and device identity; private mock
service and GIO tests passed. See `src/drives.rs`, `src/associations.rs` and
`src/trash_restore.rs`.
Run `(cd bd-files && ./scripts/check)`. Optional
`(cd bd-files && ./scripts/visual-smoke)` renders a synthetic fixture in a
private nested session, never the host.

**Open work.** Multi-selection, constrained recursive copy, bulk rename,
archive validation, drag-and-drop, volume-specific trash/restore, physical authorization/mount and real
input/accessibility checks.
