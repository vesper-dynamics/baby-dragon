# bd-activity-management — spaces for doing things

People sit down at a computer to do something. They should not have to manage virtual desktops, browser profiles, container tooling or security mechanisms separately before they can start. The desktop helps them enter, resume and leave the right environment for their activity.

## Spaces and activities

- **Ordinary workspace:** organize windows for coding, writing or another task. A virtual desktop is an organizational boundary, not automatically a security boundary.
- **Kept isolated space:** e.g. banking or work. Retain explicitly scoped apps, settings, identity, files and permissions when the space closes. Reopen it naturally.
- **Protected space:** kept sensitive files or activity material, with natural encrypted storage, lock/unlock, scoped access and recovery. See [protected spaces](protected-spaces.md). Encryption and isolation are distinct protections.
- **Temporary/disposable space:** e.g. inspect an unfamiliar website without polluting the regular environment. Start with a clean isolated context, show its status clearly, stop the owned processes and remove the disposable state on close. Deliberate exports are the only intended retained artifacts.

One uncomplicated choice of what to do should establish the appropriate behavior. Show whether a space is ordinary, isolated, protected or temporary; don't imply that a browser profile or workspace alone is a security boundary. Keep the actual isolation contract visible for those who need it, not dozens of technical knobs for everyone.

## Ownership and interaction

The Spaces island (top left in the default HUD, configurable) is the natural place to manage and switch these environments, alongside ordinary workspaces. The shell owns presentation and lifecycle coordination; replaceable domain-specific mechanisms own actual isolation, resource boundaries and cleanup. Use lightweight and strong isolation methods according to the risk and verified capabilities. Do not claim anonymity, complete containment or secure deletion without proof.

[Web spaces](web-spaces.md) and [protected spaces](protected-spaces.md) describe two concrete instances of this workflow. Later designs may add saved workspace composition, task resumption, project environments and other activity-specific spaces. [bd-intelligence](../bd-intelligence/overview.md) handles scoped activity context and collaboration, not the isolation boundary. [bd-ux](../bd-ux/overview.md) owns motion and interaction; [architecture](../architecture.md) connects the parts. App activity minis are compact representations of ongoing work, not themselves isolated environments.

First prove ordinary workflows and lifecycle behavior: open, switch, resume, close, explicit export, cleanup and recovery. Verify the actual isolation and data boundaries in private tests. Do not touch the user's real browser data or claim a disposable space is secure before its backend is validated.
