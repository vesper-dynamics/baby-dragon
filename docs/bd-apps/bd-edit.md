# bd-edit — text, code and Markdown editor

A focused native editor using the shared bd-editor document engine and bd-gui. The document is the main surface, with a minimal header, tabs, familiar shortcuts and project navigation when requested. It covers ordinary text, code, configuration and Markdown files in one application.

Markdown editing includes a live rendered preview synchronized in both directions with the source, using the position-linked implementation from synweft. Source, preview and related document views preserve the current document, selection and relevant viewport as the surface changes. The text and preview remain part of the same editing activity.

A selected passage can be discussed with [bd-chat](bd-chat.md), with a stable reference back to the source and review of proposed edits. The editor owns its document buffer, revision, selection, undo, save and apply operations. Existing file navigation, editing, conflict-aware saving and project search remain useful. See [synweft migration](synweft.md) and [bd-ux](../bd-ux/overview.md).
