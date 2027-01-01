# synweft — migration

Synweft's combined editor, conversation and Git workspace is being split into independent Baby Dragon applications. Its useful functionality has the following destinations.

| Source functionality | Destination |
| --- | --- |
| Conversation, attributed messages, saved activities, activity journal interface and discussion navigation | [bd-chat](bd-chat.md) |
| Review conversation, proposal presentation and references to the work being discussed | [bd-chat](bd-chat.md) and the relevant domain app |
| Text/source editing, project and file navigation, document anchors, selection references, edit review/apply and saving | [bd-edit](bd-edit.md) |
| Markdown syntax, native preview, source-linked scrolling in both directions and rendered-block navigation | [bd-edit](bd-edit.md) |
| Repository selection, worktree status, diff navigation and Git review interface | [bd-vcs](bd-vcs.md) |
| Document model and anchors | Existing `bd-editor` |
| Durable activity journals, revolving context windows and prepared evidence | Existing [collaboration and context foundations](../bd-intelligence/overview.md) |
| Git engine | Existing `bd-git`, shared by bd-vcs and [spool](spool.md) |

The new apps share the desktop's contextual surfaces and activity relationships rather than recreating the combined workspace. Synweft's existing stored activities and conversations are migration material for the shared collaboration layer and bd-chat. The dedicated bd-notes application is also being retired; Markdown belongs in bd-edit.
