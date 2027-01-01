# bd-ux — Baby Dragon design system

[Architecture](../architecture.md) defines code ownership; [bd-apps](../bd-apps/overview.md) defines individual applications.

## Vision

The computer should feel like a place where you do things, not a machine you have to operate. Make it clean, minimal, attractive, responsive and natural. Useful things are obvious and within reach; controls that aren't relevant to the current activity quietly disappear. The experience should feel familiar without inheriting decades of unnecessary chrome. Baby Dragon is **AI-native, not AI-dependent**: intelligence and collaboration are integral to the environment, available wherever they are useful. Ordinary deterministic operations keep working when inference or a provider is unavailable.

## Design principles

1. **Connection.** Controls remain visually connected to what they open. Menus, panels and expanded islands emerge from their logical origin; compact and expanded forms are recognizable as the same object rather than disconnected interfaces.
2. **Purposeful motion.** Movement communicates a change in function, focus or relationship, not merely decoration. Transitions respect the means of interaction, respond immediately to intent, reverse naturally and settle into a quiet state.
3. **Context.** Information and controls appear according to the activity. Essential actions remain readily available; secondary actions emerge when useful and recede afterward. The same control can take a compact or detailed form and move between appropriate surfaces without changing its meaning or behavior. Islands have a distinct purpose, not simply a decorative shape.
4. **Continuity.** Existing content stays in place whenever possible. The task is one adaptable work surface, with supporting regions that grow, shrink or rearrange while preserving work, selection, focus and state. Unrelated controls retain their positions.
5. **Hierarchy.** Shape, spacing and contrast establish the relationship between content, controls and surfaces without excessive borders or labels. Shared appearance and component states make the suite consistent across applications, independent of the selected theme.

Familiar symbols, direct interaction and predictable keyboard behavior keep the experience natural and accessible. People arrange and adjust the interface through direct manipulation, with visible feedback from the actual surface. Routine deliberate actions need no redundant confirmation; consequential operations receive explicit review. Visible states reflect real data, pending work or failure rather than simulated functionality.

The desktop applies the same language to configurable spaces, information and system controls, the app dock and activity islands. The dock is for apps; activity islands represent ongoing work and can expand or detach without losing their state. Overlay reveals preserve the work, including true fullscreen. Collaboration follows the activity across independent apps with explicit grants.

## Design areas

| Design area | Contract |
| --- | --- |
| [Visual language](visual-language.md) | Content hierarchy, shared theme/tokens, typography, spacing, icons, surface roles and chrome |
| [Surfaces and islands](surfaces-and-islands.md) | One-sheet surfaces, shell composition, contextual controls, minis, expansion/detachment, lifecycle and placement |
| [Interaction](interaction.md) | Contextual actions, navigation, menus, search, selection, focus, feedback, keyboard/touch and accessibility |
| [Motion](motion.md) | Shared, smooth, purposeful, reversible animations and responsive behavior |
| [References and review](references-and-review.md) | References and review of the experience |
