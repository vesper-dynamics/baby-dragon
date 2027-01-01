# Praxis — task and operation management

Praxis makes organized work explicit. A task retains its purpose, plan and evidence while attention moves between operations. It is domain-neutral: a person, deterministic automation, one model or multiple specialist workers can use the same task contract. The coordinator does not own app semantics, rendering or execution authority.

## Task state

| Component | Meaning |
| --- | --- |
| Objective | Desired outcome, purpose and acceptance criteria |
| Constraints | Requirements, permissions, resources, preferences, exclusions, deadlines |
| Plan | Versioned direction, operations, dependencies, decisions, progress and evidence references |
| Participants | Human, software or model roles and applicable authority |
| Operation ledger | Intention, actual action, actor, result, attempt/revision, evidence and verification |
| Lifecycle | Ready, active, awaiting input/authority, blocked, paused, failed, cancelled or completed |

Knowledge lives in authoritative sources and [collaboration history](bd-collaboration.md); a task refers to it. [Context management](context-management.md) prepares and continuously refreshes useful bounded information; a task can draw selectively from prepared collaboration windows for each operation. [Attention](attention.md) prioritizes what needs work. A plan can be simple, exploratory or hierarchical as needed.

## Operation cycle

1. **Orient:** evaluate objective, constraints, plan and current evidence; determine completion, blockage or next work.
2. **Focus:** choose one meaningful bounded operation, with prerequisites, expected outcome and verification method.
3. **Prepare:** retrieve relevant skills, inputs, evidence and applicable constraints; resolve missing or stale facts.
4. **Act:** perform the operation through an appropriate participant/tool and the domain's authority boundary. Request review or authorization only where required.
5. **Observe:** record actual results, partial effects, errors and uncertainty. Intended actions and zero exit statuses are not proof of completion.
6. **Consolidate:** preserve meaningful findings, decisions and evidence references; release temporary working context.
7. **Reassess:** compare against acceptance criteria, revise the plan, continue, pause, seek input, cancel or report.

A coordinator can compose nested tasks or run independent operations concurrently when dependencies, resources and authority allow. Parents receive compact child outcomes, not entire transcripts; serialize conflicting mutations. Deterministic transitions are preferred where sufficient. Task and operation lifecycles distinguish a proposal, authorization, execution, observation and verification.

## Authority and recovery

The person may redirect, edit, skip, perform or interrupt a step. Validate the actual chosen operation, not a superseded proposal. Scope approval to the target, effect, revision and applicable lifetime. Plan revisions preserve objective and constraints unless explicitly changed. Record why consequential revisions occurred.

Failures may require inspection, adaptation, bounded retry, compensation, help or stopping. Do not assume cancellation rolls changes back. Resume by revalidating relevant assumptions; reopened work needs fresh evidence. Completion means criteria are satisfied, or an explicitly accepted partial outcome, with evidence, deviations and outstanding work accurately represented.

## Existing foundation and validation

`bd-praxis` implements goal, constraints, plan revisions, execution ledger, successful attempts, unresolved steps and evidence-gap queries without advancing the plan. Superseded evidence cannot verify reopened work. The host supplies commands, actual measurements and verification; a model cannot attest evidence. Weft uses this foundation for reviewed command drafts and exact file/permission checks without executing files as proof. See [weft](../bd-apps/weft.md).

The task contract can apply to troubleshooting, system changes, software, research, writing or ordinary activities. Test revision, stale evidence, failure/partial effects, manual intervention, independent or nested work, model substitution, context isolation, pause/resume, cancellation and verified acceptance independently of the host UI.
