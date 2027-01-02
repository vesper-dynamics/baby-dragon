# Surfaces and islands

An island is a small, bounded presentation of state and the most relevant actions. It is not merely a rounded rectangle. It has an owner, a reason to exist, a predictable lifecycle and a logical anchor. An app may still open as an ordinary independent window. See [interaction](interaction.md), [motion](motion.md) and [architecture](../architecture.md).

## 1. Surface hierarchy

| Surface | Job | Default behavior |
| --- | --- | --- |
| Primary sheet | The actual task: document, diff, conversation, picture, library, settings page | Stable content-first window; no permanent unrelated panels |
| Contextual control island | The actions relevant to the active selection, playback or operation | Shows near its content when useful, recedes when irrelevant |
| Shell status island | A persistent semantic entry: spaces, information, system controls | Compact at rest; opens a related surface on demand |
| App dock | Pinned/running applications and ordinary window groups | Stable positions; no activity controls crowding it |
| Activity island / mini | An ongoing task that remains useful while attention shifts | Compact, interactive, expand/detach and resume same activity |
| Expanded surface | More depth for an island's existing task | Anchored to its trigger; not a duplicate disconnected tool |
| Detached window | Ordinary full work surface, independently usable | Same live domain state, selection, activity and permissions |
| Transient feedback | Notification, tooltip, short progress/result | Shows briefly, then recedes; important events remain accessible |

These are presentation roles, not a restriction that every surface must be a Wayland layer or every app must have a mini. Never add an island when a normal direct button is simpler. Only an activity that benefits from remaining available deserves a mini; the dock remains the way to find apps.

## 1.1 Continuous adaptable surfaces

One sheet does not mean one immutable rectangle. Within an activity, the primary surface changes form as the person's attention changes. Related content can grow, shrink, become peripheral, rearrange or fold away. Changing from a list to a selected item, browsing to editing, or an overview to a detailed review is a transformation of the same work, not a series of disconnected pages. Maintain a visible relationship between the originating object and changed presentation. A normal application window is one living work surface: the actual layout animates between useful arrangements rather than hiding one page and displaying another. Regions enter, expand, recede and reverse their motion within the surface while the primary work remains live.

An adaptable surface retains document/repository/conversation identity, current selection, draft, scroll, playback and other live state. Alternate views can preserve their own viewport while referring to the same underlying object; source/preview/diff/navigation are representations, not copies. The person can intentionally compose more than one primary view (e.g. editor plus terminal) when a task genuinely benefits; unrelated apps opening must not automatically divide the work. Reserve explicit navigation or separate windows for meaningfully different tasks, with an obvious way back.

The quiet periphery may in time make relevant capabilities available based on the current activity and learned preferences, but it must never silently move the main work, steal attention or infer permission. The person can correct the arrangement. Immersive presentation hides the HUD and peripheral surfaces, then restores the exact useful previous composition without reconstructing state or manually rearranging windows.

## 1.2 Unified application header

The application header combines window chrome, relevant controls and context into a single compact surface. Its visual structure is familiar across applications while its contents reflect the activity.

- **Left:** application actions, with an expanding menu for deeper controls where useful.
- **Middle:** contextual information and navigation, such as the current location, document or active tabs.
- **Right:** window controls. A few contextual actions may sit immediately before them.

When space runs out the middle yields: it shortens or scrolls while the actions and window controls keep their place.

The header remains minimal, with space for the content rather than redundant labels or additional toolbars. Its visibility follows the activity: some applications keep it present, while immersive surfaces reveal it when needed and let it recede afterwards. Content can also stand on its own without a header.

## 1.3 Contextual control islands

Related actions and information form compact islands around the primary work surface. Each island has a distinct purpose and a natural position in relation to the content and the other controls. Together they create a coherent interface without filling the surface with permanent toolbars or unrelated controls. A control adapts its presentation to the available space and task: a compact volume control and its detailed mixer access the same live state and operations. The control retains its identity and interaction semantics wherever it belongs, whether within an app, island or shell surface.

The composition follows the activity. An island reveals the controls that are useful in the moment, expands when more detail is needed and recedes smoothly when attention returns to the content. The underlying work retains its position and continuity throughout. The compact control and the expanded surface read as one object changing form: its anchor stays fixed, its outline continuously reshapes, and the originating controls remain in reach. Unrelated islands and click targets stay where they were. Motion clarifies this relationship rather than decorating it.

## 1.4 Choosing a surface

Use the lightest surface that serves the moment.

| Surface | When it fits | Work behind it |
| --- | --- | --- |
| Menu | Choosing one action or value | Visible; an outside click dismisses and still reaches its target |
| Popover | Brief detail or a few controls belonging to one trigger | As for a menu |
| Side region or inspector | Navigation or properties used alongside the work | Visible and usable; the work makes room |
| Sheet | A longer secondary task that is finished and then put away | Visible and in place |
| Island | Ongoing activity or live controls worth keeping in reach | Visible and usable |
| Dialog | A decision that must come before anything else | Visible and in place, but inert |

A context menu opens at the pointer and offers actions for what is under it; each remains available by another route. Opening any of these surfaces leaves the work's position, selection and draft unchanged.

## 2. Desktop HUD

The HUD is the lightweight collection of islands and the dock surrounding the current work. It is visible or available as needed without becoming a permanent barrier to the content. The arrangement below is the default, not a required layout. People can configure the position, size, order, visibility and display of individual HUD elements without altering their meaning or interaction.

```
+-------------------------------------------------------------+
| [Spaces]             [Date / time]        [System controls] |
|                                                             |
|                   CURRENT WORK / WINDOW                     |
|                                                             |
|                                                             |
|           [Activity mini] [Apps / tasks] [Activity mini]    |
+-------------------------------------------------------------+
```

The main dock stays stable. Additional minis occupy separate contextual positions, not a constantly moving dock. Continuity applies at desktop scale too: a mini and the full app are related representations of one activity, not different copies. Use a shared layout policy; exact overflow behavior and maximum simultaneous minis need review against small screens, multiple displays and 4K. Do not permanently cover content with a strip.

- **Spaces (default top left):** virtual workspaces, potentially kept/temporary environments. See [activity management](../bd-activity-management/overview.md). Clearly distinguish organizational and security boundaries.
- **Information (default top center):** date/time at rest; hover reveals notification control; event animations recede while history stays available. Calendar and notifications belong here.
- **System (default top right):** separate Wi-Fi, volume, Settings and session triggers; Wi-Fi, volume, session lead to one unified system panel. Gear opens Settings; expanded/detached Settings preserves domain state. No media player or notification history here.
- **App dock (default bottom):** pinned apps/running groups, gentle proximity magnification with stable click targets. Group picker shows real titles/state and direct focus/close. Apps/search is one shared palette (dock and Super+Space), bottom input/results above.
- **Activity minis:** now playing, conversation, an active Git review, editing work, a transfer or a timer when useful. They are not duplicate taskbar entries or a place to put every installed app.

The preferred desktop HUD islands do not reserve permanent space. Ordinary windows may cover them; hide only overlapping islands, and reveal over content at their appropriate edge. A floating window in a gap must not affect another island. True fullscreen fills the output, regardless of bars; intentional reveal overlays without changing geometry. Optional traditional layouts may reserve space by choice. Appearance, placement, ordering and visibility are independently configurable. Allow the HUD on chosen displays, with separate island configuration and a coherent choice of local/all-window lists. Background/tray icons have a quiet overflow area; optionally pin the few a person needs rather than fill the HUD. A configurable attention request can reveal a hidden surface without disrupting work.

## 3. State and lifecycle

Use a common vocabulary so app and shell designs can describe identical behavior:

| State | Meaning |
| --- | --- |
| Absent | No relevant task/surface; nothing drawn or hittable |
| Resting / compact | Minimal state and obvious entry point, no unnecessary controls |
| Peek | Passive hover or event preview; no focus steal, no side effect |
| Expanded | User deliberately opens relevant controls/detail anchored to the origin |
| Detached | Same task becomes a normal window; authoritative state is preserved |
| Dismissing | Reversible exit; releases focus/input appropriately and retains visible content until transition ends |

An activity may persist in compact form after the full surface closes; explicit stop/end is distinct from collapse/dismiss. Closing a mini does not silently terminate playback, discard draft changes or abandon a transfer. A transient event can go absent once acknowledged or timed out; important information remains accessible through its proper history. Do not use an ambiguous close control for an irreversible effect.

```
absent → compact ⇄ peek
             ⇅        ↘
          expanded ⇄ detached
             ↓
          dismissing → compact or absent
```

Actual allowed transitions depend on role. Clicking toggles or deliberately expands; hover previews stay while crossing from anchor into the revealed area, then retract when leaving both, without stale pointer state. Escape and outside click dismiss a transient surface and restore prior focus without swallowing the unrelated target click. Explicitly focused text input can acquire focus. Keyboard and touch have an equivalent route, not hover-only.

A single owner supplies one authoritative state and one logical activity identity. Transition between layer surface and ordinary window may involve separate native surfaces/processes; do not pretend Wayland surface roles can be converted in place. Coordinate show/hide to avoid visible duplication and preserve selection, scroll, draft, playback, pending operation and focus. The receiving window acknowledges readiness before the previous view disappears when needed. Failure keeps the existing useful surface and reports the real issue.

## 4. Placement and context

Anchor the expansion to the trigger or associated content. Open above bottom controls, below top controls or beside the relevant content; constrain within the actual display/work area. Keep unrelated targets stable. If space is limited, choose a sensible alternate edge, overflow or detached surface instead of clipping. Don't steal focus because an edge is revealed or a notification appears. Visual and input regions follow the same transition; absent/hidden areas never intercept clicks.

## 5. Activity island patterns

| Activity | Compact | Expanded | Detached |
| --- | --- | --- | --- |
| Music | track identity + play/pause, contextual next/previous | transport/current queue and relevant details | full library/player |
| Chat | conversation identity + user-relevant status | same conversation and bottom composer | full chat window |
| VCS | repo/change or review status | pending changes and selected review | native bd-vcs work surface |
| Transfer | target/progress/cancel when applicable | actual file/activity detail and error/retry | owning app |
| Settings | system trigger/state | unified system controls, fuller settings view where useful | regular Settings window |

Other useful transient representations include a timer, current meeting/event, an in-progress download or a newly captured screenshot; a temporary preview can open, save, annotate or drag the actual item, then recede without losing it according to its retention policy. Device/microphone/camera activity must be truthful and clear.
