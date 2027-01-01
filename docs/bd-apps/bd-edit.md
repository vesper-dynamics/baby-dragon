# bd-edit — text, code and Markdown editor

A focused native editor for ordinary text, code, configuration and Markdown files using the shared `bd-editor` document engine and `bd-gui`. The document is the primary surface; chrome stays minimal and contextual. Follow [bd-ux](../bd-ux/overview.md).

## Surface and controls

- When no file is open, centered `Open` and `New` actions sit on the empty canvas.
- The unified header holds the leading inline menu (`File`, `Edit`, `View`), document tabs, drag space, contextual `Save` when the active document has unsaved changes, contextual `Edit | Split | Read` view switcher for Markdown files, `Find` (`Ctrl+F`) and trailing window controls.
- The project explorer collapses smoothly to a slim edge rail with its own toggle (`Ctrl+B`) so project navigation stays discoverable without crowding the header.

## Markdown and editing

Markdown files support three continuous views over the same document buffer, selection and scroll state (`Ctrl+Shift+M`):

- **Edit:** source editing with Markdown syntax highlighting.
- **Split:** side-by-side source and live rendered preview synchronized in both directions.
- **Read:** full-sheet rendered Markdown view; clicking any rendered block jumps directly to that source position in `Split` view.

Code and plain-text files keep the header free of Markdown controls while supporting syntax highlighting, Git gutters, split panes, project search, Quick Open, Find/Replace and Code, Vim or Helix keymaps.

## Collaboration and foundations

A selected passage can be discussed with [bd-chat](bd-chat.md) with a stable reference back to the source and explicit review of proposed edits. The editor owns its document buffer, revision, selection, undo, atomic conflict-aware save and apply operations. Native Wayland presentation uses `bd-gui` and `bd-theme` (defaulting to Dragon). Ordinary editing operates without inference. See [synweft migration](synweft.md).
