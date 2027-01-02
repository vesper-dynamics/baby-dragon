# Development philosophy

Baby Dragon is built for a world in which people work with AI and AI writes much of the software they use. The design of software needs to reflect that change. The time and effort once required to implement or replace a substantial system need not define what we build forever. We expect software to change frequently as ideas, technology and the needs of its users evolve.

The enduring value is the purpose of the software, the work people do with it, the knowledge and decisions that informed it, and the behavior that has been established through use. An implementation is a means of providing that value, not something we need to preserve simply because it took a long time to write. Stable, proven infrastructure remains valuable; its usefulness, not its age, is the reason to keep it.

## Software composed of understandable pieces

A large system can emerge from small, independently understandable pieces. Baby Dragon is one coherent environment made from independent repositories, applications, services and shared libraries. The separation gives each part a clear purpose, a manageable boundary and a place where changes can be made and tested. An agent working on one capability can enter the repository that owns it rather than load an entire desktop into context.

Within a repository, small cohesive modules and source files make behavior easy to find, read, understand and modify. A file with a clear responsibility, concise descriptions of its interfaces and meaningful names gives both a person and an AI a useful mental model of the code. Straightforward Rust, explicit data and predictable contracts are more valuable than unnecessarily clever abstractions. Size is a consequence of good separation, not an arbitrary line limit; dividing one coherent behavior into many tiny pieces can make the system harder to understand.

Shared functionality belongs in shared components so an improvement naturally benefits its consumers. Independent repositories do not mean independent copies of the same behavior. Clear interfaces let those components evolve separately while remaining part of a consistent whole. Reuse mature software and existing libraries where they fit; replace or adapt implementations when there is a real benefit.

A common API language makes independently developed libraries feel like parts of the same environment. Consistent naming, types, resource lifecycles, errors and explicit effects help contributors discover and use an unfamiliar interface without relearning conventions. The contracts are predictable while their implementations remain free to evolve. Existing APIs and source code move toward these conventions when changed, with deliberate migration where consumers depend on the old behavior. The [development skills](bd-intelligence/skills.md) define the focused `bd-api-design` and `bd-rust` foundations without prescribing every implementation choice.

## Context-aware development

Understanding the relevant part of a large system is the important work. An AI should be able to move from a high-level objective to the specific component, interface, source and evidence that matter, rather than carrying every detail of every repository with it. Different participants can work on well-separated areas while remaining aware of the contracts that connect them.

A compact project map provides the overall topology and routes a question to the responsible subject or repository. Repository documentation explains purpose, ownership, important entry points, dependencies and the current state of the work. Source files describe their own responsibilities. Focused examples and tests provide concrete context when a question becomes more specific. The useful depth is discovered as needed rather than loaded all at once. [bd-skills](bd-intelligence/skills.md) makes the common development practices available as small reusable foundations and task workflows, so people can direct work without repeatedly restating the same guidance. That makes AI-assisted development part of the environment itself: its frameworks, interfaces and reusable development knowledge evolve together, independently of the particular AI model or tool used to extend them.

This fits the broader [intelligence architecture](bd-intelligence/overview.md): relevant information can be prepared in small contexts and incorporated into the current activity without an ever-growing transcript. A change to a shared interface may require wider context, but a local change should not require understanding the entire system. This makes focused work faster and leaves more room for reasoning about the actual problem.

## Documentation as part of design

Documentation provides a useful representation of the current system for people and AI. The overall design communicates purpose and relationships. Subject documents describe individual areas. Repository guidance helps a contributor find the relevant code and understand local concerns. Implementation and verification evidence belong near the source.

The project guide is the navigation counterpart to bd-skills: one locates the
relevant source owner, design and dependency relationships; the other supplies
the practices needed for the task. Together they let an agent start with a
small context and expand it deliberately as work requires. A handoff describes what is true now, what is broken or untested, and useful next work; Git already preserves its evolution. Shared guidance has one home, and local guidance adds only what is particular to that component. A version map makes the relationships between independently developed repositories intelligible. Keeping documents current and concise is more valuable than accumulating transcripts, stale directions or copies of the same information.

## Rapid evolution with continuity

Software developed with AI can be modified, refined, recombined or replaced far more often than in the past. A useful design makes that normal. Meaningful contracts, independent components, shared foundations and clear ownership preserve the things that matter as implementation changes. Small focused checks, shared test infrastructure and real workflow verification provide evidence that a change works within the whole environment. This is particularly valuable when several people and AI agents contribute to the same project.

Rapid generation is not the same as good software. Simplicity, usability, security, compatibility, performance and reliable recovery remain important. The goal is to make these qualities understandable and verifiable without slowing every change down with unnecessary complexity.

Baby Dragon is intended to demonstrate this philosophy: a large, cohesive system that remains understandable and easy to change, even as the intelligence doing the implementation becomes more capable.
