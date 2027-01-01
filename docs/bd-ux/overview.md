# bd-ux — Baby Dragon design system

[Architecture](../architecture.md) defines code ownership; [bd-apps](../bd-apps/overview.md) defines individual applications.

## Vision

The computer should feel like a place where you do things, not a machine you have to operate. Make it clean, minimal, attractive, responsive and natural. Useful things are obvious and within reach; controls that aren't relevant to the current activity quietly disappear. The experience should feel familiar without inheriting decades of unnecessary chrome. Baby Dragon is **AI-native, not AI-dependent**: intelligence and collaboration are integral to the environment, available wherever they are useful. Ordinary deterministic operations keep working when inference or a provider is unavailable.

## Design areas

| Design area | Contract |
| --- | --- |
| [Visual language](visual-language.md) | Content hierarchy, shared theme/tokens, typography, spacing, icons, surface roles and chrome |
| [Surfaces and islands](surfaces-and-islands.md) | One-sheet surfaces, shell composition, contextual controls, minis, expansion/detachment, lifecycle and placement |
| [Interaction](interaction.md) | Contextual actions, navigation, menus, search, selection, focus, feedback, keyboard/touch and accessibility |
| [Motion](motion.md) | Shared, smooth, purposeful, reversible animations and responsive behavior |
| [References and review](references-and-review.md) | References and review of the experience |

### Design principles

1. **One continuous, adaptable surface.** Each app primarily serves the current task: document, diff, conversation, picture or library. Focus determines its composition; primary work grows and supporting content recedes or rearranges smoothly. Related representations share actual state rather than appearing as disconnected pages. Keep essential controls readily available and reveal secondary controls at their logical origin.
2. **Obvious and natural.** Familiar symbols, direct interaction and predictable focus/keyboard behavior. Minimal does not mean hidden, inaccessible or ambiguous. No confirmation for routine deliberate actions; explicit review for consequential operations.
3. **Contextual islands.** The dock is for apps. Activity minis are for work that remains relevant. A mini can expand or detach into an independently usable native window with the same state. Don't add islands without a real reason.
4. **Separation, personalization and continuity.** The desktop HUD separates spaces, information, system controls, app dock and activity islands by purpose. Their placement, ordering, size and visibility are configurable; the default arrangement places spaces top left, information top center, system controls top right and the dock below. Overlay reveals never resize the task; fullscreen means the entire output. Context and collaboration follow the task across independent apps with explicit grants.
5. **Continuous motion with purpose.** GPU-accelerated GPUI allows surfaces to transform, scale and rearrange naturally. Motion establishes relationships and follows intent; reversible transitions preserve state and stable targets without focus theft. The desktop feels alive during interaction and quiet/efficient at rest.
6. **One visual system.** Shared bd-theme and bd-gui primitives; consistent control semantics, icon family, motion and window chrome. Dragon is the default black/blood-red identity; theme selection remains separate from layout.
7. **Real behavior.** Every visible state corresponds to actual data or a truthful pending/error state. No faked functionality, thumbnails or unsupported control. Validate actual input, keyboard, display, accessibility, performance and service effects.
