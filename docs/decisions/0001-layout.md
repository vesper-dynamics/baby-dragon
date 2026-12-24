# Independent checkouts with a small shared map

**Accepted for local development, 2026-12-16.**

Weft is the first shared-library consumer. Each component can change on its own branch and has an independent test command. The overview contains short reading routes and a revision file. The parent directory deliberately has no Cargo manifest or Git index. No program requires the overview at runtime.

A project with unpublished dependencies needs the corresponding siblings even if a feature is disabled. Use exact path dependency versions for local development and record integration commit IDs separately. Never treat a Cargo lockfile as a content pin for a path dependency. Select public distribution and registry arrangements only when release ownership is clear.

Repository names use bd-component. Rust replaces the hyphen with an underscore. Executables use a compact bd prefix such as bdprocess. Weft retains its existing name. The CLI framework is bd-cli. Domain operations remain ordinary Rust functions and can serve another frontend without parsing arguments.
