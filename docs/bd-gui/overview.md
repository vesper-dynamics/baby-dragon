# bd-gui — shared native GUI framework

`bd-gui` is the sole graphical interface gateway for native Baby Dragon applications and desktop surfaces. It owns the pinned GPUI and `gpui_platform` (0.3.0) foundation and is organized into six areas: `runtime` (application and window lifecycle, rendering, platform surfaces), `primitives` (layout, drawing, text, images, input, focus), `components` (reusable controls, fields, lists, menus, icons, widgets), `surfaces` (window chrome, `WorkSurface`, `Island`, overlays, temporary presence), `motion` (shared animation and retargeting), and `appearance` (semantic styling and inherited `bd-theme` appearance). Applications compose their own interfaces through `bd-gui` without depending on GPUI directly. Document state and action authority remain in the application or the shared domain crate, not in a widget. See [desktop](../bd-desktop/overview.md), [shared UX](../bd-ux/overview.md), [architecture](../architecture.md) and [individual app designs](../bd-apps/overview.md).

## What the crate supplies

- Application and window lifecycle (`RuntimeApp`, `ShutdownPolicy`, `AppWindowSpec` builders, `open_window`, `open_window_with_guard`, `install_close_guard`, `spawn_and_activate`, fullscreen helpers), validated window identity, logical sizing and negotiated native/client decorations; explicit background, full-span panel, centered dock, passive notification/edge overlay, detached popover and launcher surfaces with validated `LayerMargins` and `LayerKeyboard`, display queries (`DisplayInfo`, `window_display`, `window_scale_factor`, `observe_display_changes`), and native surface lifecycle/handoff helpers (`dismiss_surface`, `toggle_surface`, `set_pass_through`, `set_input_bounds`, `after_painted`). Native popups request a grab and have an in-window fallback if unavailable.
- Automatic semantic appearance inheritance from `bd-theme` (`start_theme_sync` inherits `Theme::PRODUCT_DEFAULT` when no saved user preference exists, with `start_theme_sync_with_preview` reserved for preview surfaces): fifteen desktop palettes (Dragon, Dark, Light, Vesper, Obsidian, Dawn, Aurora, Ember, Matrix, Ocean, Forest, Rose, Solar, Arctic and Midnight), stable role IDs, scaled typography, labels, focus and contrast cues. Explicitly saved settings and appearance bundles are shared live across participating open apps; no file is written merely by starting an app.
- Shared typed action/command registry, keyboard traversal, shortcuts and availability; menus and callbacks produce intent, and hosts recheck actual authority.
- Virtualized lists and trees, scrollbars, split panes, menus, dialogs, typed drag proposals, draft settings, modal focus isolation and restoration.
- Continuous work surfaces animate the arrangement of persistent content and contextual regions using shared motion. The initial surface supports a collapsible leading or trailing side region with a stable edge toggle; the graphical showcase demonstrates this behavior.
- Contextual islands share the compact, expanded and dismissed presentation lifecycle. Anchored geometry expands into the same surface from the leading, center or trailing edge, keeping the compact controls stationary while the corner shape transforms. Activity state remains with its owner. The activity island reference demonstrates reversible expansion, independent work controls and retained draft content.
- Native text fields, Unicode selection, caret, clipboard, UTF-16 composition, and bd-editor-backed multiline document fields for bd-edit and bd-chat. Document widgets do not perform file I/O.
- Keyboard/accessibility semantics: focus stops, accessible text runs and modal titles. Real screen-reader, mixed-direction and physical IME behavior remains an acceptance test.

Keep display output, compositor input, app launch, networking, IPC, authentication and file mutations in separate owning projects. A GUI action is never an authorization by itself.

## Shared implementation direction

bd-gui should own reusable native chrome, the one shared titlebar and drag behavior, contextual control/island presentation, motion primitives, accessible focus/navigation, and shared visual tokens with bd-theme. App-specific UI consumes those contracts rather than copying controls. The [bd-ux standard](../bd-ux/overview.md) sets the experience, [app designs](../bd-apps/overview.md) set domain needs, and the [local integration](../bd-intelligence/local-ai-integration.md) defines what crosses app boundaries. Keep renderer-neutral pieces reusable by [bd-terminal](../bd-terminal/overview.md) without coupling their I/O. Actual implemented APIs/tests belong in the source repo, not this design note.

## Header menu pattern

Applications with several named menu groups use a reusable expandable header region. The ordinary contextual content and the named groups occupy the same allocated area; neighbouring actions, navigation and window controls retain their positions. The shared component handles expansion, group switching and dismissal, while the application supplies its menu groups, actions and the work surface to which focus returns. Simple anchored menus remain appropriate for applications with fewer controls.

## Checks

Run `./scripts/check` from bd-gui. The native/headless gallery verifies painting, typing, tab traversal, disabled actions, Unicode preedit and commit, document undo, million-row virtualization, modal focus restoration and typed drop rejection. Private compositor tests exercise real rendering and theme synchronization. Real physical input/drag, external file drops, accessibility and mixed-DPI work still needs testing.

Source: [foundation contract](https://github.com/vesper-dynamics/bd-gui/blob/main/docs/foundation.md), [bd-gui](https://github.com/vesper-dynamics/bd-gui), and owning app HANDOFF.md files.
