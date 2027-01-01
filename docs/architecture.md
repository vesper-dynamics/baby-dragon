# Baby Dragon — architecture

Baby Dragon is a modular, AI-native Linux desktop and application environment, implemented primarily in Rust. Native graphics use Wayland, Smithay composition and GPU-accelerated GPUI. The system is composed of independently developed repositories with clear responsibilities and shared interfaces.

## System structure

| Area | Responsibility |
| --- | --- |
| [bd-compositor](bd-desktop/compositor.md) | Display, composition, window placement, input and session boundaries |
| [bd-desktop](bd-desktop/shell.md) | Shell, configurable HUD, launcher, system controls, notifications and activity surfaces |
| [bd-ux](bd-ux/overview.md) | Shared experience, interaction, motion and visual design |
| [bd-gui](bd-gui/overview.md) / bd-theme | Native graphical framework, reusable controls and shared appearance |
| [bd-terminal](bd-terminal/overview.md) | Terminal input, presentation, reusable terminal UI and command-line interfaces |
| [bd-apps](bd-apps/overview.md) | Independent applications and domain-specific behavior |
| [bd-activity-management](bd-activity-management/overview.md) | Activity workflows, workspace and space lifecycle, isolation and protected environments |
| [bd-connect](bd-connect/overview.md) | Device and external integration, sharing and peripherals |
| [bd-intelligence](bd-intelligence/overview.md) | System-wide intelligence, collaboration, context, attention, reasoning and capability integration |

## Intelligence and integration

| Component | Responsibility |
| --- | --- |
| [Attention](bd-intelligence/attention.md) | Perception, focus and priorities |
| [Context management](bd-intelligence/context-management.md) | Continual information preparation, compaction and retrieval |
| [Collaboration](bd-intelligence/bd-collaboration.md) | Active revolving windows, selective merging, persistent activity and knowledge |
| [Praxis](bd-intelligence/praxis.md) | Objectives, task state, operations and verification |
| [Agents and models](bd-intelligence/agents-and-models.md) | Reasoning, worker coordination and model transport |
| [bd-skills](bd-intelligence/skills.md) | Local discovery and retrieval of reusable task and foundation skills |
| [Local AI integration](bd-intelligence/local-ai-integration.md) | bd-bridge, bdctl, bd-mcp and authorized native capability access |
| bd-editor | Shared document state, anchors, revisions and editing semantics |

## Relationships

The compositor manages native surfaces and input; the shell presents the desktop and activity interfaces. Applications use shared foundations and own their domain state and operations. The dock represents applications, while activity islands represent ongoing work that can expand or detach without losing continuity.

Intelligence spans the environment. Collaboration and context connect activity across independent applications; attention directs relevance; Praxis and agents organize and carry out work through authorized native capabilities. The local bridge provides a common capability boundary, with MCP adapting that boundary for external AI clients. Providers and models are replaceable; ordinary deterministic operations remain independent of inference.

The common design language is shared across components, not duplicated in individual applications. Component interfaces and ownership enable changes and replacement without breaking the coherence of the system.

See [design](design.md) for the documentation layout and [development philosophy](development-philosophy.md) for the approach to building and evolving the system.
