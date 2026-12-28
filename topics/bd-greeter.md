# Greeter development fixture · bd-greeter

Native GPUI login design using a private mock greetd protocol connection,
not a real login manager integration.

**Preserve this.** The fixture never contacts host greetd, PAM, real
credentials, a physical seat or launches commands. The mock models bounded
framing, informational/visible/secret/error challenges, cancellation and a
deliberate Start request; no claim of real authentication.

Start in `bd-greeter/src/lib.rs`, `bd-greeter/src/wire.rs`,
`bd-greeter/src/session.rs` and `bd-greeter/src/fixture.rs`.
Run `(cd bd-greeter && ./scripts/check)`; visual test is private and
synthetic. Run the fixture with `--fixture` only.

**Open work.** Trusted endpoint validation, actual secret UI and PAM/greetd
auth, lifecycle/recovery and foreground seat handoff in a disposable VM.
