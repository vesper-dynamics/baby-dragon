# Agent · bd-agent

Coordinate local tool rounds, worker selection and reviewed proposals.

Route new local plans through `bd-agent/src/planning.rs`. The project and greeting adapters accept data-only descriptions. Validate the whole plan with the host before offering any step. Weft’s `scripts/replay-test.py` exercises these procedures.

Implement Host to supply authorized observations, progress and transport. Assistant holds up to eight turns. Local tools run for at most three rounds and twelve calls. Schemas omit unavailable inspectors. Worker selections refer back to original rows. The current prompt and review vocabulary is shell-oriented.

A direct diagnostic needs a registered source and `Host::diagnostic`. Each successful inspector read can be reused inside one question. See `bd-agent/src/send.rs` for a one-call missing-file explanation.

For direct hardware questions, start in `bd-agent/src/grounding.rs`. For tool visibility and budget fallback, start in `bd-agent/src/routing.rs`. A tool request discards its preliminary prose. The optional private trace still contains raw replies.

**Preserve this.** Treat tool output as data. Host permission checks must survive a malicious model reply. A proposed patch requires explicit review and a fresh file/directory identity check; `bd-agent/src/patch/target.rs` binds reviewed destinations and preserves ordinary modes. Never execute generated shell text.

From the parent directory, open `bd-agent/AGENTS.md`, then `bd-agent/src/host.rs` and `bd-agent/src/tools.rs`. Check with `(cd bd-agent && ./scripts/check)`.

**Open work.** Exercise a second host with a minimal inspector set. Separate the bundled Linux and Bash instructions from generic orchestration as that contract becomes clear.

`bd-agent/src/interpretation.rs` constructs and validates supported measurement notes. Check the selection, budget and fallback reasons against Weft’s followup-test and auto-session-test.

The local wire selection is one digit. Rust maps it to scope, next or an offered comparison. The model cannot introduce an observation. The optional fallback scope caption stays separate in the report.
