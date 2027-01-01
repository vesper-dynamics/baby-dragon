# Attention

Attention is how the environment directs limited perception, computation and presentation towards what matters. It is not the context store, and it is not restricted to what enters a model's prompt. It encompasses user focus, active objectives, events, ongoing tasks, relevance, urgency, resource scheduling and how the environment quietly makes useful things available.

## Focus and peripheral awareness

- **Focused:** the person's current work and deliberately selected objectives. Give this the relevant detail, controls and capabilities.
- **Peripheral:** ongoing activities, expected outcomes, relevant changes and potential interruptions. Maintain lightweight awareness even while the person is occupied elsewhere.
- **Background:** work that remains recorded and resumable without occupying the surface or consuming constant expensive inference.

Focus is explicit and correctable. Attention can be distributed among foreground work, parallel activities and pending events; switching focus changes priorities, not the ownership, existence or authorization of those activities.

## Perception and attention loop

1. Observe authorized semantic events and state changes. Prefer instrumented app/service events, structured interfaces and accessibility data; selectively use visual/audio perception when necessary and granted. Pixel changes alone have no semantic significance.
2. Assess the change against current intent, activity, expected outcomes, novelty, urgency, freshness and uncertainty. Incoming events can redirect attention; goals can request closer observation. Maintain peripheral awareness of failures and user interruptions.
3. Direct [context management](context-management.md) toward relevant subjects or observations, and draw selectively from prepared [collaboration windows](bd-collaboration.md). Attention can request deeper information, tools, people or models while the active working context retains its continuity. Observation, preparation and reasoning can proceed at different rates.
4. Make relevant state or controls available through [continuous surfaces and islands](../bd-ux/surfaces-and-islands.md), or notify when a meaningful interruption is justified. The person can correct priorities or choose a different activity.
5. Reassess after new observations, human input and verified effects.

Temporal perception distinguishes unchanged state from missing/stale information. Coalesce repetitive progress instead of processing every frame or message. Reconcile dropped events against actual state. Concurrent observations and operations retain their own identifiers, expected changes and cancellation paths; never infer a successful outcome from an attention signal.

## Attention and interaction

The desktop remains configurable. Relevant activities can appear in functional compact forms: a player, build, transfer, conversation or reviewed operation. The person can deliberately expand, detach, return, stash or compose work; preserve focus, selection and the layout where appropriate. Changes in relevance may suggest a capability or presentation but must not silently move the main work, steal focus, interrupt repeatedly or destroy state. Keyboard/touch/accessibility alternatives are essential.

Applications provide semantic state and appropriate controls; nonintegrated clients receive limited ordinary window behavior rather than fabricated app semantics. Attention may apply to a set of documents, a terminal operation, a background agent, an external device or a user interaction; it is the same underlying prioritization concept independent of presentation.

Example: while editing code, a build runs in the background. Routine progress remains peripheral; a real failure becomes relevant, links to the original diagnostic, and may make a contextual review available. The person's editor stays put. Once the issue is resolved and verified, the surface and attention recede.

## Boundaries and validation

Attention signals are suggestions about relevance, never permission, identities or facts. Observe only authorized sources; avoid pervasive screen/keystroke collection, secret access or global monitoring. Use bounded event subscriptions, deterministic filters, adaptive sampling, caching and local inference where suitable; resource limits and interruptibility apply. An unavailable attention engine must not break ordinary interactions.

Verify focus restoration, user correction, missed or duplicate events, stale-state recovery, unwanted interruptions, prioritization, relevant availability, idle resource use and latency across different display arrangements and simultaneous activities.
