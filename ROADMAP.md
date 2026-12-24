# Development priorities

## Synweft

Exercise Wayland title bar controls, physical typing, IMEs, clipboard, accessibility and save dialogs using [the Synweft guide](../synweft/docs/interface.md). Next, preserve the activity through restart and resolve external edits before offering in-place saves. Use the [ownership decision](docs/decisions/0003-synweft.md) to keep collaboration storage, document authority, Git and presentation independently testable. Broader observation, persistent attention indexes and a shared service remain future experiments.

## Stabilize the current applications

The [framework](docs/decisions/0002-terminal-framework.md) supports a shared document, a multi-rate monitor and a clean downstream build. Next, stress long lines and retained history, test real device latency over SSH and multiplexers, and compare alternative document storage using identical edit traces. Keep shell submission isolated from document review.

1. Repeat Weft signal handling, job control and the guided local model checks on a Linux PTY with local sockets. Keep the shell usable offline. Require clean release and recovery tests before distribution.
2. Test the shared APIs from clean sibling checkouts. Benchmark large histories, collaborative edits, evidence selection and UI redraws. Capture p95 and p99 alongside memory, workload and machine conditions.
3. Test completion insertion with real shell adapters across both the CLI framework and applications using custom grammars. Preserve machine-readable output, permission checks and direct invocation. Do not extend the router before there is a real need.
4. Let multiple document clients drive scalable storage and participant identity. Require agreement with the bounded CRDT under randomized replay.

## Wider direction

An Arch-based Linux image with a tested rescue path, package tools, typed operations, local knowledge and encrypted storage are design directions. They have no implementations in this checkpoint. Add a shared crate only when it has a clear owner and a tested consumer.

## Deferred exploration

Living Context would connect authorized revisions, commands, observations and evidence across cooperating applications. A possible first experiment is resuming one Weft development task after restart. Full desktop attention management, continuous tracking and cross-application inference remain deferred. No background collection was added.
