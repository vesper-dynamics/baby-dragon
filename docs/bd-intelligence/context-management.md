# Context management

Context management is the continuous process of making information useful. It keeps knowledge organized, current, compact and accessible so that people, applications and AI can work with what is happening now, without constantly sifting through huge amounts of raw data. It is more than retrieval before a model request: it prepares and maintains useful representations as work evolves.

[Collaboration](bd-collaboration.md) owns the CRDT-based revolving windows and longer-term storage. [Attention](attention.md) helps direct what should be observed more closely or made available. Context management can serve either attention-driven work or explicit requests, including deterministic applications that do not invoke a model.

## Continual preparation

Information comes from authorized sources such as logs, documents, application state, activity history, system records, observations and earlier decisions. The context layer selects what is relevant, organizes related material, compacts repeated or superseded information, preserves important differences, and refreshes its representation when things change.

A prepared context might represent a build, a document, a collection of logs, a research question, a sequence of system changes or a particular task. It can contain concise findings, relevant facts, unresolved questions, competing explanations and references to the original source. The current working set stays small; deeper evidence remains reachable.

Different representations can be maintained at different levels of detail. New observations can update an existing representation incrementally rather than causing every source to be reread or resubmitted. Context preparation can use inexpensive deterministic tools, local workers or specialized models as appropriate. It does not require an expensive model to be continuously running.

## Working with revolving windows

The goal is to keep the working AI informed and oriented, not exhaust its attention or context budget. An active window carries the conversation, present objective, what is happening and the knowledge relevant to that work. Other windows can hold prepared information for particular subjects, investigations, parallel tasks or perspectives.

A worker can prepare a window independently. The active AI can inspect its compact presentation, select and merge the parts relevant to the current task through collaboration, and investigate original evidence on demand. It keeps its existing context rather than starting from another window's entire history. The context layer then adapts the resulting working representation to the relevant budget.

For example, hundreds of system log entries may become a compact diagnostic window with a timeline, important errors, common patterns, recent changes and links to exact records. The AI working with the person can bring across the relevant observations in a few lines, then retrieve the original records if an explanation needs more scrutiny. Context can continue to update the diagnostic representation while the conversation proceeds.

## Knowledge and relevance

The underlying information belongs to its authoritative sources and collaboration history. A compacted representation is not a replacement for those sources. Importance, recency, relevance and freshness are different: an old decision can be immediately relevant, while recent repetitive activity may be unnecessary. Preserve provenance, uncertainty, contradictory observations, coverage and omissions so compactness does not distort reality. Stable participant profiles are different from the evolving working context.

Context passes between consumers at appropriate levels of detail and within practical resource limits. A model request is one possible representation, not the purpose of the context system itself. Local versus external access follows the applicable scope and data-sharing choices.

## Existing foundation

`bd-context` provides scoped evidence selection, freshness checks, relevance ranking, bounded compaction of related/competing evidence and local or explicitly approved external packets. `bd-collaboration` already supplies persistent activity records and movable, mergeable context windows. These foundations support continual preparation and selective exchange.

See [attention](attention.md), [collaboration](bd-collaboration.md), [Praxis](praxis.md) and [agents and models](agents-and-models.md) for their respective responsibilities.
