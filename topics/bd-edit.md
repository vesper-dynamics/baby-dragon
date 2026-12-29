# Standalone Vesper Edit · bd-edit

Native text/source editor; separate from Synweft's collaborative workspace.

**Preserve this.** The shared bd-editor session inside bd-gui DocumentField
owns editing, history, native input and Code/Vim/Helix maps. No second
editor engine. Files, project search and Git reads are explicitly local.
Save is deliberate, exact observed content/identity, atomic same-directory
replacement or no-clobber creation. Dirty buffers cannot close silently.
Never change host MIME defaults.

Begin at [bd-edit](../../bd-edit/README.md), then
`bd-edit/src/files.rs`, `bd-edit/src/project.rs`, `bd-edit/src/find.rs`,
`bd-edit/src/git.rs` and `bd-edit/src/view/mod.rs`.
Optional code presentation in bd-gui adds theme roles, source gutter and
monospaced text. `./scripts/check` in bd-edit tests synthetic disk state,
actual local Git, UTF-8 find, split/headless edit and staged text defaults.
`./scripts/visual-smoke` maps and captures only a private nested editor.
The explorer starts collapsed, toggled by Project/Ctrl+B, and Ctrl+P reveals Quick Open. The supervised suite stages `org.babydragon.edit.desktop` and BabyDragon-only
MIME defaults; explicit user defaults take precedence.

**Open work.** Physical keyboard/IME/assistive use, full parser and grammar,
large-file responsiveness, native chooser, app-specific logout save protocol,
and optional explicitly enabled language servers.
