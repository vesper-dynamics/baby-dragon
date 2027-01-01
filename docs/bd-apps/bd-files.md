# bd-files — native file management

The primary surface is the current folder and its contents. The file manager should be immediately useful as a daily replacement for a conventional file manager, independent of AI. Follow [bd-ux](../bd-ux/overview.md), especially [continuous surfaces and islands](../bd-ux/surfaces-and-islands.md) and [contextual interaction](../bd-ux/interaction.md).

- At rest: familiar Back, Up and current location; Enter navigates. No redundant Go or Refresh button; data refreshes naturally wherever supported. Keep the titlebar draggable.
- Places use recognizable icons with useful labels. Navigation and selection remain stable when a menu opens; hamburger/More appears near its content. New Folder/add actions are unambiguous and appear where useful.
- Ctrl+F reveals a real filter; close restores the folder surface and previous context. Support normal file navigation, tabs/split views when deliberately needed, sorting/selection, type-aware preview, Open With, Trash, copy/move and removable storage.
- Related representations adapt continuously: selection can reveal contextual actions or expand a preview without losing the folder view, scroll and selection; an intentional second pane is a composition, not a permanent requirement. Essential operations remain discoverable with keyboard, pointer and touch.
- File operations use actual scoped paths and state, report progress/errors, allow cancellation when appropriate, and review consequential changes. No silent overwrite or fake successful operation. Device mounting/eject follows [bd-connect](../bd-connect/overview.md).
- AI may link a selected file/folder only through an explicit scoped capability; no blanket file access. Keep ordinary file management independent.

Acceptance: actual temporary-folder workflows, keyboard and focus return, resizes, contextual filter/menu/preview, conflict-safe copy/move/Trash and removable-device behavior. Preserve useful existing code; settle design before restructuring.
