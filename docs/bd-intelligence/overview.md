# bd-intelligence — intelligence throughout Baby Dragon

Baby Dragon is **AI-native, not AI-dependent**. Intelligence is part of the environment in which people do things: conversation, perception, attention, context, collaboration, reasoning and action work across applications. The system is not a collection of conventional apps with separate chatbots attached. Ordinary deterministic operations continue when inference is unavailable.

The enduring thing is the work and the collaboration, not the software presenting it. Preserve its identity, data, goals, relationships, history, evidence, decisions, permissions and verified outcomes. Applications, tools, models and interfaces can evolve independently without losing that continuity.

## Design areas

| Area | Responsibility |
| --- | --- |
| [Attention](attention.md) | What matters now: perception, focus, priorities, peripheral awareness, adaptive observation and availability of relevant surfaces and capabilities |
| [Context management](context-management.md) | How information becomes useful: continuous preparation, filtering, organization, compaction, refresh and retrieval into bounded working representations |
| [Collaboration](bd-collaboration.md) | Where continuity lives: active CRDT-based revolving windows, selective merging, longer-term storage, activity identity, participants, decisions and relationships |
| [Praxis](praxis.md) | How work proceeds: goals, constraints, plans, bounded operations, observation, verification and adaptation |
| [Agents and models](agents-and-models.md) | Reasoning, coordination, model/worker selection, provider transport, budgets and explicit data egress |
| [bd-skills](skills.md) | Reusable working practices that agents discover and load for the task at hand |
| [Local AI integration](local-ai-integration.md) | Shared native capability access: bd-bridge, bdctl, bd-mcp, providers, session identity, grants and diagnostic history |

Existing independent libraries (bd-collaboration, bd-context, bd-editor, bd-praxis, bd-agent and bd-provider) supply reusable foundations. The bridge exposes real capabilities; app/service owners implement them. [bd-chat](../bd-apps/bd-chat.md) is a native conversation and activity surface, not the intelligence system itself.

## The relationship between parts

Attention directs the environment towards what matters. Context continuously prepares and refines information so that useful knowledge is ready, without overwhelming immediate work. Collaboration provides the living structure: independent revolving windows, selective merging, and persistent knowledge beneath them. Praxis keeps the purpose of the work and agents apply reasoning and capabilities.

```
                Attention and intent
                   ↙           ↘
          Current work        Relevant sources
               ↕                    ↕
      Active working window    Context preparation
               ↕                    ↕
          Collaboration ←→ Prepared windows
               ↕
      Durable activity and knowledge
```

A person and AI can remain in one conversation while a different worker prepares useful information in another window. They bring across the relevant parts, keeping the current conversation, task and knowledge intact. Details remain reachable through evidence links. The prepared windows are useful beyond AI: an app, a person or a deterministic process can use the same compact information. The work evolves continuously rather than repeatedly rebuilding a huge prompt.

Attention influences relevance; context prepares information; collaboration maintains continuity. Authority and actual effects remain with the appropriate participants and domain capabilities.

## The experience

A person can talk, type, manipulate the native interface or work in a terminal. The same conversation and activity can reference a document, code change, music queue, system issue or other work, with relevant capabilities available across focused surfaces and islands. The person can redirect, correct, interrupt or take over without losing the thread. Independence of implementations enables replacement, not fragmentation. There is no mandatory cloud dependency, universal observation, model-specific desktop architecture or general-purpose root agent.

[bd-ux](../bd-ux/overview.md) owns presentation and interaction; [architecture](../architecture.md) owns system-wide boundaries. Each subject has one design home here.
