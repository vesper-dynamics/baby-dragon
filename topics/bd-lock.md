# Session lock protocol fixture · bd-lock

A development-only Wayland client exercising the compositor's private
ext-session-lock protocol implementation. Not a live screen lock. A separate guarded libpam fixture now tests real authentication against synthetic credentials only.

**Preserve this.** The public compositor runtime never advertises this
experimental lock until the blank-frame presentation gate is proved;
a failed or abandoned lock must never reveal the unlocked scene.
Only an authorized fixture connection can test configured SHM surfaces
and unlock. No host credentials nor physical DRM/VT access.

Start in `bd-lock/src/main.rs`, `bd-lock/src/protocol.rs` and
`bd-lock/src/buffer.rs`. Run `(cd bd-lock && ./scripts/check)`.
The compositor's dedicated external probe smoke tests simulated presentation,
authorized unlock and abandonment; actual virtual host presentation stalled.
`./scripts/pam-fixture-check` in bd-lock uses private passwd/shadow/PAM
configuration and the installed libpam: correct synthetic account verified;
wrong password, cancellation and unknown user denied. Never connected to unlock.

**Open work.** Reliable post-presentation acknowledgement, lock-surface
rendering, real GPUI lock UI and authentication, native seat/VT security,
and protocol isolation with other Wayland capabilities.
