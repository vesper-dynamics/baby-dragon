# Agents and models

Intelligence is a native participant in the environment. Reasoning, model transport, worker coordination and task authority are distinct. Models are replaceable and can operate locally or through explicitly permitted external services. No particular model owns the user's task, persistent knowledge or app state.

## Orchestration

- [Praxis](praxis.md) provides the task and operation lifecycle. [Attention](attention.md) helps select priorities; [context management](context-management.md) supplies the bounded relevant working set. The agent chooses suitable authorized capabilities or asks for evidence, proposes actions, evaluates observations and requests independent verification.
- A primary reasoner and specialist workers can use different context sizes, models, costs and capabilities. Select a deterministic tool or small local worker when sufficient; escalate only when required. A worker can maintain or prepare a separate information window while the primary AI stays with the current conversation or activity. Its useful observations become available for selective merge rather than wholesale transcript transfer. A worker's result is attributed evidence or interpretation, not permission. Model substitution between operations preserves task continuity.
- Keep time, inference, tool rounds, concurrency and data budgets bounded. Cancel/interrupt/retry explicitly, preserve in-flight work and partial effects, and limit repeated failed attempts. Do not make the user manage token counters or runtime details during ordinary work; diagnostics remain available when useful.
- The person can interact through native conversation, voice, terminal, app controls or direct manipulation. AI helps with the actual activity rather than forcing repeated manual transfer of output between isolated chats.

## Provider boundary

`bd-provider` owns profile validation, endpoint/model selection metadata and request/stream transport. It accepts different local and explicitly approved external packet types; local worker endpoints are numeric loopback, local tool packets do not go to HTTPS, and payload capture is opt-in. Caller owns permission for external data transfer. Provider capabilities, costs, supported reasoning settings and failures are explicit. Provider retries consume real independent budgets.

`bd-agent` coordinates bounded tool rounds, worker selection and reviewed proposals using a host that supplies authorized observations, transport, progress and tool actions. Existing APIs are shell-oriented; shared contracts must also serve native apps without inheriting Weft-specific prompt or review semantics. Direct diagnostic measurements, structured proposals and model responses are distinct. Agent/worker output is untrusted data; host policy and exact domain validation survive malicious or mistaken replies.

## Collaboration and verification

Agents are participants in [durable collaboration](bd-collaboration.md), identified separately from principals, model/provider and editor replica. Proposals preserve authorship and fresh revisions; actual effects occur through owning native capabilities or approved host operations. Reasoning cannot grant authority, attest verification, or silently execute generated shell text. Local integration and permission checks remain external to the model. AI-produced explanations preserve evidence links, uncertainties and coverage.

Validate provider substitution, rejected/invalid responses, scoped evidence, external egress refusal, unavailable workers/model, cancellation, resource limits, reviewed edits and independently verified outcomes. Keep the model-free direct path for ordinary operations, rather than introducing a fragile dependency on a model's response.
