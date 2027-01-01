# Local AI integration

The capability boundary connects native apps and services to intelligence. Expose each operation once through the owning provider, then let authorized clients discover and use it. The bridge is model-neutral, not a reasoning engine, context store, UI framework or general shell access.

## Architecture and actual implementation

```
Session launcher → bd-bridge session → compositor + shell
                         │
                   private local broker
                         │
       bdctl (CLI) ──────┼────── bd-mcp (stdio)
                         │
              native clients / app providers
```

- **bd-bridge** is an independent Rust repo containing session recorder, broker, typed client/provider protocol and `bdctl`. The launcher starts it alongside the compositor; it survives shell restarts, records the actual session, builds, termination and logs, and retains recent session records so diagnosis works after a crash. Session diagnostics are distinct from durable [collaboration history](bd-collaboration.md).
- **bd-mcp** is a separate thin on-demand stdio adapter. It maps the same authorized catalogue to MCP tool schemas and forwards typed requests. It owns neither model inference nor extra capabilities. Local command-line clients use bdctl; MCP clients use the same bridge via bd-mcp. No network listener, tunnel or cloud service is required for attached local clients.
- The implemented native protocol uses bounded newline-delimited JSON, versioned hello/request/reply and private user-owned Unix sockets with peer UID checks. A provider answers through a nonblocking link; the broker validates arguments and permissions, routes and reports errors. Today only the exact compositor process started by the recorder can register the desktop provider. It uses no private shell-control credential.
- Native sessions are selected by default; nested/test sessions require explicit identity (`BD_BRIDGE_SESSION`). If no session runs, retained session information is still available; live desktop questions correctly fail. Never silently target another desktop.

## Implemented read-only capabilities

| Capability | Actual state |
| --- | --- |
| `session.status` | Running state, build identities, update/session exit information |
| `session.history` | Recent session records and their outcomes |
| `session.log` | Bounded filtered current/previous session logs; best-effort redaction |
| `desktop.health` | Shell state/restarts, lock and logout |
| `desktop.layout` | Displays, work areas, panels, windows' app/geometry/workspace/state; no titles, identifiers or contents; refused under secure lock |

The catalogue is fixed in bd-bridge; providers do not define arbitrary names or model-facing descriptions. `bdctl status`, `health`, `layout`, `history`, `log`, and `--json` expose the actual questions. Named cooperating clients use `bdctl --as NAME`; `bdctl allow NAME [CAPABILITY]` and `revoke NAME` manage an explicit allowlist, read on each call. bd-mcp starts with `--as NAME`; tool access is rechecked even if a client retains an old tool list. New tool discovery may require refreshing/reconnecting the client.

The source and handoffs record isolated whole-session and real compositor/shell smoke tests (grant/revoke, shell/compositor crash). Physical console-session testing is not established by that evidence. Current limitations: no writes/control, no independently registered shell/app providers, no dynamic tool-change notification, log redaction is best effort. Both repos are present and clean at the inspected checkout.

## Integration contract

Extend the same provider-oriented boundary to cooperating apps and services. Each stable capability has an owner, version, typed request/result/error, declared effects, required authority, supported features and useful description. Trusted catalogue metadata determines discovery; untrusted source data cannot define instructions or register arbitrary commands. Authenticate providers against a verified session/instance; invalidate stale identities and disconnected providers. Native clients use native typed APIs; MCP adapts for external model clients, not internal app-to-app transport.

Providers remain authoritative for actual app state. Surface selection, activity ID, document/repository/item revision, selected ranges and explicitly shared content can link an activity to a capability without continuously capturing every screen or file. App-owned operations and the bridge coordinate through clear contracts, not duplicated state or implementation.

Prefer bounded typed observations and subscriptions for changing state. Report live capability availability and actual effects; use capabilities only when relevant to [attention](attention.md), [context management](context-management.md), [Praxis](praxis.md) and [collaboration](bd-collaboration.md). Model/client changes do not require modifying app behavior.

## Trust and authority

Current grants are cooperative **same-user** controls, not a hostile-process sandbox or cryptographic identity. A program running as the same user can read/change user files or claim another name. Do not mistake the current named grants for strong isolation. Real side-effecting or sensitive capabilities need separately designed authenticated/authorized principals and enforced domain/OS boundaries, precise scope, revision, approval and revocation. Do not expose compositor control tokens, arbitrary shell/raw input, privileged credentials, broad file/clipboard/screenshot access or lock/auth control as ambient tools.

Default deny. Secure session identity, private runtime paths, bounded protocol, validated arguments and fresh targets, safe audit metadata, honest error/partial-state reporting. Grant expiry/revocation must work at the appropriate boundary; sensitive context egress is independently controlled. Local transport does not imply returned data stays local if a remote model is involved. Honor secure lock and never use logs as instructions.

## Acceptance

Exercise actual entry points and providers in isolated real sessions: grant/refusal/revocation, invalid arguments, unknown capability/version, wrong/stale session or provider, disconnect, timeout, resource bounds, shell reload and crashes, secure lock, logout, history and redaction limits. Real operations require observable outcomes and domain-specific verification, not mock success. Keep live updates recoverable and ordinary desktop operation independent of bridge availability.

Source: `bd-bridge` README, HANDOFF, catalogue, wire, client, broker, record and grants; `bd-mcp` README, HANDOFF and protocol; compositor bridge provider and session launcher.
