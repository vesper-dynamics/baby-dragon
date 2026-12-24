# One activity across native views

Accepted for local development in 0.5.0-dev.

Synweft is the first native graphical application in Baby Dragon. The product name follows Weft. Its independent checkout composes compiled views for editing, conversation, review, Git and a searchable menu. Begin with a single package per new repository. Keep plugin modules local until a separate dependency or consumer warrants another crate.

## What belongs where

| Boundary | Responsibility |
| --- | --- |
| [Synweft](../../../synweft/docs/plugins.md) | Own the activity, authorize actions, map target IDs to anchors and route focus. |
| [bd-editor](../../../bd-editor/docs/replicas.md) | Own collaborative document state, exact revision checks, undo and anchors. |
| [bd-collaboration](../../../bd-collaboration/docs/architecture.md) | Order messages and decisions in a scoped journal. Preserve attribution and expose gaps. |
| [bd-git](../../../bd-git/README.md) | Interpret Git state independently of the editor and journal. |
| [bd-gui](../../../bd-gui/README.md) | Adapt GPUI and bd-theme roles for native presentation. |

A person can change focus while keeping an unfinished note, draft and review. An anchor follows a position through edits. Approval expires when the replica changes. The first sample uses a scripted suggestion and an optional read of an explicit Git root. The sample remains disposable. An explicit local file starts a separate session without the sample proposal. The host can export the draft to a new destination. Run the [review scenario](../../topics/synweft.md).

## Integration direction

An embedded journal can later support workspace recovery if the host binds it atomically to documents, anchors, identities and views. Exercise interrupted writes and external Git operations before relying on recovered state. Future clients may share a versioned service with scoped grants and opt-in history. bd-context would select fresh authorized evidence, Praxis would own verification and bd-agent would coordinate work. No service or background collection is required by this decision.

Keep the terminal framework independent. Future terminal and desktop Git views should agree on status and exact source revisions. Preserve existing offline shell behavior. Revisit the plugin boundary before loading third-party code or sharing activities between independent writers.
