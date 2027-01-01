# Interaction and contextual controls

**Active design standard.** A person should see what they are doing and the next obvious action, not all possible operations. [Surface vocabulary](surfaces-and-islands.md) and [visual language](visual-language.md) are shared; app-specific workflows belong in [bd-apps](../bd-apps/overview.md).

## 1. One-sheet discipline

Make the content the primary sheet, with a continuous composition that adapts to the current activity. Changing focus within a related task should rearrange the surface and preserve state, rather than force a page transition. Preserve only the essentials at rest: the task's identity, core navigation, any control that must be immediately available for ordinary use, and window drag/close. Secondary controls appear when the current operation makes them useful. Avoid always-present duplicate toolbars, status panels, permanent sidebars, huge labels and buttons that repeat an already obvious action.

Make context visible and predictable, not clever or mysterious. User control always wins; do not rearrange unrelated targets, assume an activity or invoke an operation merely because the pointer moves. An adaptive interface can suggest without taking over.

## 2. Common interaction patterns

- **Navigation:** back/up/current location, familiar keyboard shortcuts, immediate search on demand. File path Enter navigates; remove redundant Go/Refresh (automatic updates where supported). Ctrl+F reveals filter/search, Escape restores normal surface.
- **Selection:** select a passage, file, change or object; reveal relevant actions close to it. Preserve selection and content position when expanding a control. A scoped action affects the selected target, not everything in the app.
- **More/menu:** one consistently placed hamburger for additional commands; named menu groups expand adjacent to that trigger using the [shared header-menu pattern](../bd-gui/overview.md#header-menu-pattern). Sidebar controls on the side of what they open. Maintain dependable empty titlebar drag space.
- **Direct manipulation:** people arrange and adjust actual interface elements wherever practical, seeing their intended placement or effect as they work rather than editing an abstract form. Sliders use click, drag and wheel where appropriate; speaker icon toggles mute, readable live value and true readback. Dock click launches directly, toggle behavior for existing window is familiar; grouped windows show actual titles and states. Do not add repetitive confirmation for routine actions.
- **Search/launcher:** one bottom input with results above; same Apps/Super and Super+Space surfaces, no parallel search panels. Apps mode opens favorites and app discovery; typing enters the same search, while Super+Space focuses it directly. Less-used apps remain discoverable in a simple grid/list. Search apps, installed games, settings, system tools, files and useful simple calculations/date arithmetic; distinguish local from web results and use the chosen web provider. Ranking should tolerate ordinary typos and favor repeated selections when appropriate. Bindings remain remappable with explicit conflict handling. Keyboard arrows/Enter/Escape, instant typing focus on explicit opening, no persistent search bar unless the task is search.
- **Switching/window placement:** familiar Alt+Tab and snap/restore, Super+D for Show Desktop, no focus changes merely from hover. Visual switcher is a separate design to verify; real thumbnails only when genuine selected window capture exists.
- **Feedback/review:** display actual pending, error, success, cancelled, unsupported states in context. A preview describes intended effects; not fake success. Offer undo where safe. Explicit review for consequential change, preserve input on errors. Disable unavailable actions with an understandable reason.

- **Clipboard and temporary stash:** Super+V opens an accessible, searchable history if the user enables it, with explicit copy/insert, pin and retention controls. A temporary stash can receive a file or clipboard item for drag/drop into the next task. Handle sensitive data conservatively; no automatic sharing or agent access.
- **Capture and notifications:** a newly captured screenshot or completed transfer may briefly reveal true state and relevant actions (inspect, save, annotate, open or drag); it recedes without blocking the active task or discarding retained content. Notifications appear once, with history and direct dismissal; quiet-app and do-not-disturb settings have clear scopes.

## 3. Per-app interpretation

| Primary sheet | Essential/resting | Contextual actions |
| --- | --- | --- |
| Edit | Document and basic file/window controls | Find, selection/review, project navigation and synchronized Markdown preview on demand |
| VCS | Relevant repository state and selected diff | File/hunk actions, staging/commit/review, branches/history when requested |
| Chat | Conversation and bottom composer | Attach current target, review, provider/diagnostics on demand; no permanent usage flex |
| Music | Library/search, actual current playback | Transport/queue and output where relevant, separate now-playing mini |
| Video | Picture | Transport, seek/audio/subtitles on deliberate input; true fullscreen |

No one app should absorb the others just to show additional functionality. [Intelligence](../bd-intelligence/overview.md) links activities and explicit context references; domain apps retain authority/data and work offline.

## 4. Focus, keyboard, touch and accessibility

All interactive controls have meaningful role, accessible name, focus state, keyboard activation and an obvious route to additional actions. Essential operations are not available only via hover, color, gesture or animation. Use visible focus and predictable tab order; maintain proper modal boundaries for actual decisions. Restore previous focus after a popup dismisses. Pointer exit must clear passive hover even across layer transitions; verify both simulated and real motion. No keyboard steal on toast or passive peek.

Touch: tap as click; long press may expose secondary action, scroll/drag behaviors are deliberate and not conflicts; text input can bring up an appropriate keyboard without covering the active composer. Touch details and assistive technology support need physical testing, not an assumption.

## 5. Context is not permission

User-selected context belongs to the activity and its app; exposing an action in the UI is not permission for an outside model or service to invoke it. Preserve exact target/revision, explicit grants and real state. See [local integration](../bd-intelligence/local-ai-integration.md). Keep private notes, clipboard, display and terminal out of blanket context.
