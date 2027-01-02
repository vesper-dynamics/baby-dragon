# bd-gui — shared native GUI framework

`bd-gui` is the sole graphical interface gateway for native Baby Dragon applications and desktop surfaces. GPUI and its platform integration are internal to the framework. Applications compose their own interfaces through `bd-gui` without depending on GPUI directly. Public interfaces follow the shared API language. Document state and action authority remain in the application or the shared domain crate, not in a widget. See [desktop](../bd-desktop/overview.md), [shared UX](../bd-ux/overview.md), [architecture](../architecture.md) and [individual app designs](../bd-apps/overview.md).

## What the crate supplies

| Area | Design responsibility |
| --- | --- |
| Runtime | Application and window lifecycle, native identity, decoration, display and platform surfaces; negotiated popups and safe handoff. |
| Primitives | Layout, drawing, text, focus and input; adaptable geometry, tracked scrolling and typed local drag. |
| Components | Shared controls, fields, menus, commands, collections, feedback, monitoring and production/media widgets. Components accept data and emit intent. |
| Surfaces | Continuous work surfaces, contextual islands, header menus, sheets, split regions, popovers and immersive controls. |
| Motion | Retargetable transitions and coordinated geometry, opacity, clipping and input regions; honour reduced motion and idle when settled. |
| Appearance | Inherited semantic roles, typography, density, shape, elevation and interaction states. |

The ordinary appearance follows the saved shared preference and defaults to Dragon. Fifteen dark and light palettes belong to bd-theme; explicit theme previews are reserved for surfaces that preview appearance. Starting an application does not write settings.

A continuous work surface preserves the work while its regions rearrange.
Use optional collapsible leading navigation and trailing inspectors, with a
stable edge toggle, and resizable split views when the work benefits from
two concurrent views. Islands reveal contextual controls through reversible
expansion, keeping compact controls anchored and preserving their activity
state. Immersive content can recede its chrome without losing access to controls.

Shared controls support keyboard and pointer interaction, wheel adjustment,
consistent hover, pressed, selection and focus states, synchronized scrolling
and virtualization for large collections. Dialogs preserve the visible work
behind them, isolate focus and restore it upon dismissal. Document editing
uses bd-editor-backed state rather than performing file I/O in a widget.
Accessibility, focus continuity and visual alignment are part of each shared
component's contract.

For implemented names, signatures and examples, use the owning
[foundation contract](https://github.com/vesper-dynamics/bd-gui/blob/main/docs/foundation.md)
(`bd-gui/docs/foundation.md` in the checkout) and the public areas in
`bd-gui/src/lib.rs`.

Keep display output, compositor input, app launch, networking, IPC, authentication and file mutations in separate owning projects. A GUI action is never an authorization by itself.

## Shared implementation direction

bd-gui should own reusable native chrome, the one shared titlebar and drag behavior, contextual control/island presentation, motion primitives, accessible focus/navigation, and shared visual tokens with bd-theme. App-specific UI consumes those contracts rather than copying controls. The [bd-ux standard](../bd-ux/overview.md) sets the experience, [app designs](../bd-apps/overview.md) set domain needs, and the [local integration](../bd-intelligence/local-ai-integration.md) defines what crosses app boundaries. Keep renderer-neutral pieces reusable by [bd-terminal](../bd-terminal/overview.md) without coupling their I/O. Actual implemented APIs/tests belong in the source repo, not this design note.

## Header menu pattern

Applications with several named menu groups use a reusable expandable header region. The ordinary contextual content and the named groups occupy the same allocated area; neighbouring actions, navigation and window controls retain their positions. The shared component handles expansion, group switching and dismissal, while the application supplies its menu groups, actions and the work surface to which focus returns. The dropdown opens beneath its own group, and a click outside dismisses it and still reaches its target. Simple anchored menus remain appropriate for applications with fewer controls.

## Checks

Run `./scripts/check` from bd-gui. The native/headless gallery verifies painting, typing, tab traversal, disabled actions, Unicode preedit and commit, document undo, million-row virtualization, modal focus restoration and typed drop rejection. Private compositor tests exercise real rendering and theme synchronization. Real physical input/drag, external file drops, accessibility and mixed-DPI work still needs testing.
