# Collaboration and durable activity

Collaboration is ordinary work shared between people, intelligence and deterministic tools. It survives a particular app, conversation or model. Collaboration maintains the active revolving windows and longer-term storage that give this work continuity. The activity is the common identity: intent, authored dialogue, referenced objects, decisions, work in progress, attempts, observations, outcomes and evidence. Applications can be replaced while the useful work and its meaning survive.

## Activity and history

Maintain an incremental, permissioned activity record independent of inference. A document, terminal command, build, review, device operation or background task can be part of the same activity through explicit typed relationships. Inferred relationships remain suggestions with provenance and correction; coincidence is not causation. Retain observation time separately from ingestion order and distinguish missing or stale observations.

A journal links to specialized owners rather than storing every source's contents. Source-linked system/config/package history, document revisions and original observations remain authoritative; model explanations and causal hypotheses are revisable overlays. The person can enter, leave, resume or branch an activity without reconstructing the entire conversation.

Shared state may branch and merge where convergent structures fit. Preserve incompatible claims, origins and semantic conflicts for explicit resolution. CRDTs support convergent edits and context membership, not arbitrary merging of model activations, intentions or external effects. Retention and erasure apply to snapshots, replicas, indexes and caches as well as journals.

## Revolving windows and storage

A revolving window is a living, bounded view of an activity, subject or working state. Multiple windows can coexist: the current conversation, an investigation, background work, a prepared information window or suspended activity. Each has its own identity, membership, focus, participants and relationships. Switching or leaving a window does not discard the work it contains.

CRDT-based membership and causal relationships allow authorized participants to work concurrently, branch and exchange information between windows. Selective merging brings relevant information from another window into the active working window without replacing the conversation, what is happening now or other useful existing context. Competing versions can coexist with origins intact. This is a merge of structured knowledge and collaboration state, not of a model's opaque internal activations.

The [context management](context-management.md) layer continually prepares and refreshes useful information for these windows. Collaboration maintains their identities, contents, relationships, persistence and merging. Attention can guide which window or subject becomes important, but windows also support other forms of work.

Knowledge can reside in immediate active windows, recent/resumable activities and long-term storage. These are logical tiers of continuity, not a fixed physical database layout. Older knowledge can return to an active window whenever relevant; transient or superseded information can recede. References preserve access to original documents, logs and evidence without copying those sources into every window.

## Participants and authority

Keep authenticated principal (authority), participant (attribution), replica (causal editing stream), activity/task (objective and evidence), transaction (effect boundary), session (invocation) and model/provider (inference origin) distinct. Names and replica IDs cannot grant permissions. Collaboration, review, document convergence and actual persistence/execution are separate layers.

A person can give direction, continue typing, ask for a proposal, review, accept, reject, interrupt, perform an operation or take over. Preserve explicit outcomes and meaningful authorship. Changes and external effects are applied through the owning domain's authorized interface with fresh preconditions. No automatic global data collection or unrestricted access.

## Existing foundations

- `bd-collaboration`: embedded attributed activity journal; one authoritative writer per activity, scoped cursor and gap detection after erasure; versioned checkpoints, local activity store, validation and atomic writes. Journal preserves order and rejects overflow rather than silently dropping it.
- Its context engine owns present movable windows, independent focus, OR-set membership, per-add concurrent values with origin, explicit/inferred causal links, cycle-safe traversal, fork/merge and export/restore. [Context management](context-management.md) defines the broader projection contract.
- Its separate local activity book retains typed desktop/system observations with bounded retention, coalesced adjacent identical observations and explicit omission counts; user/host supplies and authorizes events. It is not ambient collection, authored dialogue, unrestricted same-user protection or a shared daemon.
- `bd-editor`: reusable headless document state, snapshots, revision/anchors, provenance, staged proposals and concurrent edit primitives. Frontends do not fork the document engine.
- `bd-context`, [Praxis](praxis.md) and [agents/models](agents-and-models.md) own projection, task execution state and reasoning respectively. [Local integration](local-ai-integration.md) routes capabilities; it is not the activity database.

An independently running local history service is a possible host for authorized subscriptions, cross-session recovery and shared activity queries; the current library is embedded. Durable data/protocol and ownership do not depend on a particular storage engine.

## Work across apps

[bd-chat](../bd-apps/bd-chat.md) presents the conversation; [bd-edit](../bd-apps/bd-edit.md), [bd-vcs](../bd-apps/bd-vcs.md) and other apps present domain work. Shared identity, references, review and context survive surface changes. Reuse the useful synweft collaboration and editor foundations; retain data through migration.

Validate concurrent edits and explicit conflicts, attributed decisions, cursor recovery, checkpoint/restore, authorization, missing events, intentional deletion, context switching and device/application interruption. Keep execution evidence independent of model claims. Source implementation: `bd-collaboration`, `bd-editor` and their contracts.
