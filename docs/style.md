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

Where window width permits, merge app actions and tabs into a single shared
42px titlebar. Preserve window dragging, native controls and an accessible
menu for secondary commands. Use the familiar three-line Menu icon for
secondary actions, with a tooltip and accessible name, rather than a
permanent More label. Do not introduce a permanent bar just because
a capability exists.

See [UX design direction](ux-design-direction.md) for the shared Material Design
foundation: Material Symbols Rounded (`bd-gui`), the `Shape` and `Density`
scales, the three-way state rule (hover lift, accent selection, 2px keyboard
focus ring), default neutral `Dark`/`Light` palettes alongside personal Vesper
identities, and the inline header menu pattern (`HeaderMenuState`).
