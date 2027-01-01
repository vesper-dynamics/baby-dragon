# Command-line application interface

This is the design contract for independent Baby Dragon command-line applications, not a particular utility, router, shell, command catalogue or implementation roadmap. The goal is consistent, predictable interfaces for people, scripts and authorized software while preserving each app's domain-specific purpose.

[Terminal framework](overview.md) defines the shared runtime and presentation components; [bd-ux](../bd-ux/overview.md) defines common user interaction; [bd-intelligence](../bd-intelligence/overview.md) defines collaboration and capability access. Domain applications own their actual behavior and authority.

## 1. Architecture and ownership

- Each tool is independently installable, executable, testable and versioned; ordinary deterministic operations must work without a particular interactive shell, model, GUI, registry service or network connection unless the actual function inherently requires one. Typed operation discovery and interoperability with the native intelligence system are foundational aspects of the interface.
- One semantic implementation per operation. CLI parsing, help, completion and typed descriptions come from the same authoritative schema. Shared components provide behavior, not duplicated snippets.
- bd-cli owns command parsing, validation, help/completion and structured discovery. bd-terminal owns terminal lease/input/output; bd-ui owns reusable terminal presentation; bd-theme owns shared appearance; bd-search owns common search. Reuse existing domain libraries, with narrow dependencies. Do not invent one crate per concept unless real consumers justify it.
- Direct command invocation is canonical. Optional aggregate discovery/routing is a client of the same installed operation contracts, not a mandatory runtime or reimplementation. Any router resolves a trusted executable deterministically and passes argument vector, streams, signals, exits and permission behavior through unchanged. Never build shell strings from untrusted arguments.
- Separate internal domain APIs from CLI adapters. GUI or model clients may use the same typed capabilities through appropriate authorized boundaries, without requiring a terminal or parsing human-formatted output.
- Naming decisions are coordinated across the suite. Prefer short, meaningful, collision-checked names, documented canonical invocation and explicit compatibility aliases. Never silently hijack an existing executable. Prefer cohesive domains over unnecessary separate commands; do not force superficially uniform names at the expense of usability.

## 2. Command syntax and discoverability

The common grammar is flexible, not a rigid noun/verb ritual:

```
<program> [resource] <action> [arguments...] [options...]
<program> help [resource] [action]
<program> describe [resource] [action] --format json
```

Use familiar actions such as list, show, inspect, find, create, copy, move, remove, restore, verify, watch, start, stop, status, plan and apply where their meanings fit. A simple app need not implement every action or an unnecessary resource layer. Keep familiar existing syntax when it is clearer.

### Common interface conventions

| Concern | Convention |
| --- | --- |
| Help and identity | `--help` / `-h`, nested help, `--version`; immediate, no network or effects. Publish implementation and contract versions. |
| Machine discovery | `describe` or an installed versioned descriptor; stable operation identifiers and supported features |
| Output | `--format auto\|table\|plain\|json\|jsonl` when applicable; optional extra format only if useful |
| Presentation | `--color auto\|always\|never`, `--theme`, `--no-pager`, `--quiet`, `--verbose` as applicable |
| Queries | Typed sort/filter, limits and explicitly supported pagination; `--watch` only for actual watch operations |
| Timing | `--timeout`, `--wait` when relevant; document timeout scope and interruption behavior |
| Configuration | `--config`, `--profile`, `--no-config` where app configuration is supported |
| Artifacts | `--output FILE` for a requested artifact; `-` for documented stream inputs/outputs, not accidental stdin consumption |
| Effect preview | `--dry-run` or explicit plan/apply, only when meaningful; never perform the proposed mutation during preview |
| Confirmation | `--yes` can satisfy an ordinary documented confirmation; never bypass OS privilege, policy or a mandatory target-specific approval |

This table is the common vocabulary, not a checklist of flags every app must implement. Accept only flags meaningful to its domain. Recognize global flags before or after subcommands where practical; document exceptions, `--` terminates option parsing. Canonical long flags; short aliases only when obvious and non-conflicting. Affirmative booleans with explicit inverse when appropriate. Reject ambiguous or incompatible arguments with an actionable error. Repeated inputs are explicit arrays, not accidental last-wins. Path arguments are literal; shell expansion belongs to the shell, explicit pattern operations use named arguments/options. Do not parse or execute arbitrary expressions as shell.

Generate help, accessible usage examples, completion adapters and machine descriptions from the same source used for argument validation. The next useful command should be easy to find without reading source code.

## 3. Unix I/O, interaction and results

- stdout is requested data; stderr is diagnostics, warnings and progress. No unsolicited banners, model commentary or ANSI escapes in machine output.
- Auto formatting selects readable human presentation on a TTY and stable plain text in pipes. JSON is one valid document; JSONL is one typed record per line. Explicit output modes retain the same schema regardless of locale, color or terminal dimensions. Humanized units are presentation only.
- Respect NO_COLOR/TERM=dumb and terminal capability. Disable/adapt colors, hyperlinks, paging, spinners and interactive prompts when not appropriate. No unavoidable fullscreen TUI for plain commands. Interactive mode must restore input and terminal state on exit, failure and interruption.
- Never unexpectedly wait for stdin or user confirmation. Noninteractive missing authorization returns a clear error; users may choose a documented explicit input mode.
- Streaming uses bounded memory, backpressure and typed begin/progress/result/error/completion records with sequence/scope identity. A truncated or incomplete stream is not successful completion.
- Cancellation follows normal process semantics. Ctrl+C propagates to owned subprocesses, cleans resources, reports actual partial effects and restores the terminal lease; SIGPIPE should not create a noisy failure in ordinary pipelines. Do not imply rollback where an operation was only partially applied.

### Exit and error behavior

Use conventional process status 0 for success, 1 for general failure, 2 for argument/usage errors. Preserve shell conventions 126/127 and signal exits. The following extended classes are a **proposed shared mapping**, to validate against existing scripts before adopting. Domain exceptions such as search's no-match status are documented and machine-readable.

| Proposed status | Meaning |
| --- | --- |
| 3 | Required resource not found |
| 4 | Permission/policy refused |
| 5 | Conflict or stale precondition |
| 6 | Backend unavailable |
| 7 | Timeout |
| 8 | Partial application or unverified outcome |
| 9 | Unsupported capability/platform |
| 10 | Controlled cancellation, distinct from process signal |

A machine-readable failure must carry a versioned stable error code, friendly message, operation identity, applicable resource/target, retryability, safe structured details and suggested next action when meaningful. Do not put required parseable data solely in English prose, expose secrets, or report ambiguous output as success. Define whether a requested result is atomic, partial or best-effort; document idempotency and retries.

## 4. Typed operation descriptions and compatibility

Each exposed operation has one stable identifier and owner. A description records:

- Contract version, purpose, command path, typed arguments/options/defaults and examples.
- Input/output/error schemas; supported stream, query, precondition, preview and cancellation features.
- Declared effects, risk class and required permissions; not an authorization token.
- Result identity/provenance and enough metadata to verify actual outcomes.

Descriptions are machine-readable and versioned. Installed manifests, where used, must be associated with trusted package/install metadata; an untrusted manifest cannot register someone else's namespace, overwrite core commands or invent privilege. Discovery is bounded, deterministic, detects incompatible versions and conflicts, and does not execute arbitrary commands or contact a model. Callers negotiate actual supported capabilities rather than guessing from a version string.

### Shared data conventions

- Preserve raw Linux path bytes when required; distinguish display strings from byte-safe interchange encoding. Resource identifiers include a typed namespace and scope/host identity where relevant. Validate actual targets at time of use.
- Timestamps use RFC 3339 with offsets or explicitly scoped monotonic duration; never compare host-local monotonic clocks across hosts. Use numeric sizes/rates and explicit units. Stable string enums, predictable unknown-value policy.
- For live processes/resources, use durable identifiers or fresh identity checks (not a bare reused PID). Mutating operations accept revision/fingerprint preconditions where a stale read can cause harm.
- Filtering and sorting use typed fields, a shared published grammar where applicable, no shell eval. Prefer stable ordering and continuation tokens for large or changing results; offset is optional.
- Schema additions follow documented unknown-field rules. Breaking changes require negotiated version or new operation identifiers. A patch release must not silently change a field type or command meaning. Deprecation notices go to stderr with a migration path.

## 5. Effects, permissions and verification

A description of a capability is not permission to invoke it. The domain executor and actual OS/service boundary validate input, caller authority, exact resource, revision and effect. Human/script/GUI/AI clients may use different presentation, not different underlying security.

| Effect | Required behavior |
| --- | --- |
| Read | Respect actual access rights, scoped data and egress rules |
| Reversible ephemeral change | Explicit target and real readback where meaningful |
| Mutation | Validate and check current state; preview/review where consequential |
| Privileged | Authorized OS mechanisms; no blanket elevation |
| Destructive | Fresh target verification, impact preview and exact approval |
| External/persistent | Explicit audience/identity or time/scope, revocation and appropriate approval |

For consequential operations: discover/inspect → plan → validate → authorize → execute → observe → verify → report. A plan is a projection, execution a recorded effect, and verification a distinct outcome. Bind approval to principal, operation, target, arguments, revision, permitted effect and lifetime; do not infer it from a model's label or another command's exit. Stale targets fail closed. Keep sensitive logs minimized and redacted.

The AI/collaboration framework consumes this interface through [bd-intelligence](../bd-intelligence/overview.md) and the authorized local bridge when appropriate. MCP is an adapter at the external AI boundary, never the internal CLI or security contract. Tool output, files, manifests and logs are untrusted data; no unreviewed generated shell execution or hidden egress. No CLI tool should require a GUI or privileges for ordinary read-only functions that do not need them.

## 6. Configuration, portability and operational behavior

Use XDG config, data, state, cache and runtime directories; no surprise writes into source checkouts or the user's home root. Suggested precedence: built-in defaults → distribution defaults → user config/profile → environment → explicit flags, subject to administrator policy constraints. Configuration is data, not arbitrary executable code. Make active values and sources inspectable with secret redaction.

Run independently on supported Linux distributions, detect real backend capabilities and report unsupported/unavailable rather than fake functionality. Don't require Vesper Linux or Baby Dragon to use ordinary CLI tools. Reuse mature system interfaces where they fit, preserve established compatibility, and keep the app's source/package independent.

## 7. Project-wide conformance and development

A consistent standard must be implemented in shared code and tested, not merely described in prompts. Maintain a small shared test/conformance suite; per-tool tests cover its actual domain behavior. No copies of common parser, help, structured output, terminal cleanup or private test-session machinery across repositories.

| Test area | Evidence |
| --- | --- |
| Interface | Parser, invalid inputs, help/completions, descriptions, config precedence, exit/error mappings |
| Data | Stable machine schemas and golden stdout/stderr; no ANSI contamination; bounded streaming and cancellation |
| Semantics | Real entry point against private fixtures, negative/backend-unavailable cases and verification of actual results |
| Composition | Optional routing parity, manifest conflicts, version negotiation, reliable argument passing |
| Safety | Privilege refusal, scoped authorization, stale preconditions, race/path cases, dry-run no writes, redacted diagnostics |
| UX | Useful help, readable compact layout, keyboard/accessibility, terminal resize, reliable signal/foreground handoff |
| Performance | Measure cold/warm starts, idle resource use, large inputs, bounded memory, backpressure and responsiveness |
| Portability | Actual supported environments and truthful unsupported feature responses |

Use deterministic tests, temporary typed fixtures, property/differential tests where useful, actual PTY/CLI entry points and one shared test foundation. Benchmark before declaring budgets or adding optimization complexity. Keep modules small, contracts explicit and documentation short enough for an AI or person to understand the relevant part. Test a few real consumers before promising new universal behaviors.

## 8. Real workflow acceptance

The interface must support complete everyday and technical workflows, not just uniform command names. Test compositions that find and reclaim disk space, diagnose a failing service from its status/logs/process/network facts, preview and apply a system update, validate and review configuration changes, restore and verify a backup, and review/build/test a repository change. Include normal desktop actions (audio, display, connectivity, printing and power), headless administration and offline operation. The underlying mature tools and OS services remain available; this does not prescribe new binaries for every capability.

Each workflow uses the same domain operations and typed results regardless of whether a person, script, native surface or authorized agent initiates it. Preview must not write; outcome verification checks the actual resource, not merely an exit status. Test cold starts, large directories and logs, interrupted streams, backend disconnection and simultaneous human/software activity. Keep explicit rollback and partial-effect behavior where applicable.

## 9. Design references

- [Command Line Interface Guidelines](https://clig.dev/): usable help, errors and terminal conventions.
- [XDG Base Directory Specification](https://specifications.freedesktop.org/basedir/latest/): conventional storage boundaries.
- [Model Context Protocol](https://modelcontextprotocol.io/specification/): external adapter interoperability; not an internal authority model.
- [OpenCLI](https://opencli.dev/): candidate description standard to evaluate before choosing a schema, not an adopted dependency.

## Remaining design decisions

The shared architecture and principles above govern future CLI design; exact flag/profile grammar, extended exit numbers, descriptor/schema versions, trusted registry mechanism and compatibility windows still require implementation/conformance review. Avoid prematurely codifying a catalogue of tools or a particular router.

Individual shell behavior belongs in [weft](../bd-apps/weft.md), app-specific workflows in [bd-apps](../bd-apps/overview.md), and collaboration/context in [bd-intelligence](../bd-intelligence/overview.md).
