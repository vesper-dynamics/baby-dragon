# Polkit development fixture · bd-polkit

Native GPUI authentication prompt rehearsal over genuine bounded Polkit
D-Bus interfaces with an isolated mock authority. No real authorization.

**Preserve this.** Only the fixture authority's unique sender and offered
identities may request a bounded prompt. Reject duplicate/reused/invalid
cookies; acknowledgement fails closed, cancellation and timeout are
explicit. No password field or real credentials, system-bus registration,
authorization success, elevated commands or host service changes. The separate
helper fixture uses actual installed polkit/libpam on an isolated synthetic
account only.

Start at [bd-polkit](../../bd-polkit/README.md). Run
`(cd bd-polkit && ./scripts/check)` and the documented private visual
fixture. The local binary accepts `--fixture` only. The smoke verifies
mock registration/unregistration, actual typed D-Bus request lifecycle,
outsider refusal and expiration. `./scripts/helper-fixture-check` invokes
the official PolkitAgentSession/helper with private authority and synthetic
PAM. Correct test response matched cookie/UID once and was deliberately denied;
wrong and canceled challenges sent no response. No authorization granted.

**Open work.** Production trusted authority registration and real login-session
subject, credential prompts and teardown in a dedicated VM after reviewed
login and secure lock. Never install or advertise the fixture as a real
authentication agent.
