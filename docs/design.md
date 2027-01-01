# Baby Dragon — design

Baby Dragon is an AI-native desktop environment, application suite and set of reusable software foundations for Linux. It is designed as one coherent environment in which people and intelligence work together, while its applications and components remain independently usable and replaceable.

The native system is implemented primarily in Rust. The desktop uses Wayland, a Smithay-based compositor and GPU-accelerated GPUI application rendering. Shared graphical and terminal frameworks provide a consistent experience; native typed interfaces connect applications, services and intelligence without making ordinary deterministic operations dependent on inference.

Baby Dragon is distinct from Vesper Linux, the distribution that will provide it as its native desktop. Its components can also be used on other Linux systems.

## Design documentation

The design is organized into subject areas. Each area describes its purpose, relationships and intended behavior at an appropriate level of detail.

| Area | What belongs here |
| --- | --- |
| [bd-ux](bd-ux/overview.md) | The overall user experience: visual language, continuous work surfaces, contextual controls, islands, interaction and motion. |
| [bd-desktop](bd-desktop/overview.md) | The native desktop, shell, HUD, compositor, display, window and session behavior. |
| [bd-gui](bd-gui/overview.md) | Shared graphical framework, reusable components, rendering and native visual foundations. |
| [bd-terminal](bd-terminal/overview.md) | Shared terminal framework, terminal application presentation, input and command-line interface design. |
| [bd-intelligence](bd-intelligence/overview.md) | Attention, continuous context management, collaboration and storage, Praxis, agents, models, skills and local capability integration. |
| [bd-activity-management](bd-activity-management/overview.md) | Activity-centered workflows and spaces, including ordinary workspaces, isolated, disposable and protected environments. |
| [bd-connect](bd-connect/overview.md) | Integration with phones, devices, peripherals, external services and the surrounding environment. |
| [bd-apps](bd-apps/overview.md) | Individual application designs, their focused work surfaces, domain behavior and relationships with the rest of the environment. |

## Project-wide foundations

[Architecture](architecture.md) describes the overall structure, component ownership and the relationships between the parts.

[Development philosophy](development-philosophy.md) describes the approach to building adaptable software with people and AI: independent repositories, understandable source, reusable foundations, context-aware navigation and documentation.

The design documents describe the system and its intended experience. The source repositories contain implementation details, current behavior, tests and evidence. [Operations](operations/overview.md) covers building, testing and running the system.
