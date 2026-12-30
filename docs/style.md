# Writing software others can change

Start a module with a short statement of responsibility. A reader should know what it accepts, what it returns and which effects belong elsewhere. Keep public Rustdoc close to the interface. State units, ownership, bounds, error behavior and a minimal example where useful.

Give names to the values a reviewer would otherwise have to infer. Separate validation, work and commit with blank lines. Use comments to explain why order matters, why data is excluded or what would break if a guard disappeared. Delete commentary that simply narrates the next line. Keep transformations readable before formatting.

Use stable Rustfmt with each repository's settings. Keep Python and shell scripts readable with named functions, explicit errors and short control flow. Limit a source slice by behavior. A file-size target alone does not make a design understandable.

## Review checklist

- Can a human reproduce this from public inputs and one test?
- Are units and coordinate systems clear, including zero-based steps and one-based execution numbers?
- What happens on cancellation, partial input, stale data or invalid UTF-8?
- Who is authorized to read, stage, execute or write?
- Which source of truth changes, and how does the next reader find it?

## Interfaces are for use, not demonstration

Start with the thing a person came to use: document, folder, picture, music,
or video. Keep ordinary actions apparent and secondary workflows behind an
anchored menu, a contextual panel, or Settings. Don't advertise every
feature or print a row of developer shortcuts on the main surface. Keep
semantic keyboard/accessibility paths, deliberate review and visible errors.
Use the shared quiet controls rather than repeated heavy borders and
inconsistent corner radii; verify an ordinary empty view and a real
content view, not only a showcase.

Where window width permits, merge app actions and tabs into a restrained
42px titlebar. Keep a dependable draggable region separate from controls and
preserve native window actions when resized. Put the familiar three-line
hamburger at the left by default, with a tooltip and accessible name. Place
sidebar toggles on the side they control. A menu or panel must originate beside
its own control; never replace unrelated navigation or move the target.
Inline menu groups may temporarily replace their own header region and restore
focus on dismissal. Use an anchored popover for short command sets.

Use icons for familiar actions; keep labels for meaningful context, state and
ambiguity. Prefer Enter to redundant Go buttons and standard keyboard shortcuts
such as Ctrl+F to a permanently visible search field. In Files, keep Back, Up
and current location visible; navigation stays available when menus open.
For music search, use actual artist and track title first; avoid opaque
filename ranking when tags exist. Never add a permanent bar simply because
a capability exists.

See [UX design direction](ux-design-direction.md) for the shared Material Design
foundation: Material Symbols Rounded (`bd-gui`), the `Shape` and `Density`
scales, the three-way state rule (hover lift, accent selection, 2px keyboard
focus ring), default neutral `Dark`/`Light` palettes alongside personal Vesper
identities, and the inline header menu pattern (`HeaderMenuState`).

For new or changed interfaces, review **actual rendered interactions**:
empty and populated views, ordinary launch, open/close menus, drag the window,
keyboard-only navigation, compact and wide layouts, light and dark, selected +
focused states, and recovery after an error. Capture real isolated fixtures
after review; never use mockups as implementation evidence. Use shared
components before adding local styles. Record which behaviors are verified
and which still need compositor support or hardware validation.

### Motion and spatial composition

Use shared `bd-gui::motion` timing tokens and monotonic, retargetable values for interactive size transitions. Prefer brief, directional entry and quick dismissal; keyboard action is immediate. Request display frames only while changing and honour reduced motion. The Split shell separates Spaces, information/notifications, system controls and applications/interactive minis. Do not duplicate media in Quick Settings or notifications in the status island. The on-demand palette keeps the input below the results. Keep application chrome compact and spatially attached.

### Media and contextual chrome

Keep content primary. Use `bd_gui::media_controls` for small floating
control groups and prominent transport actions; use `bd_gui::motion::ContextChrome`
for surfaces that appear only while useful. Place menus near their triggers
and maintain stable content geometry. Not-playing, dragging, an open menu
and errors may hold relevant controls visible. Respect reduced motion and
focus restoration. Use one reusable implementation rather than per-app
versions, and keep playback, storage and system services out of `bd-gui`.
