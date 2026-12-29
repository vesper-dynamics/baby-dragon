# Control Center · bd-settings

Native shared appearance and explicitly reviewed Linux service controls.

**Preserve this.** No silent host mutations. Settings drafts are distinct from
applied values; stale service identities are refused. Display settings are
checked startup choices, never changes to the current Plasma or KMS session.

Start in `bd-settings/src/lib.rs`, `bd-settings/src/model.rs`,
`bd-settings/src/backend.rs` and `bd-settings/src/display.rs`. Run
`(cd bd-settings && ./scripts/check)`. Five real GPUI fixture pages have
mapped in private Wayland, with synthetic adapter mutations only.

Appearance applies the bounded shared font scale and palettes. Wallpaper
preview accepts a reviewed local PNG/JPEG/WebP with exact identity; Apply or
Default explicitly updates the shared preference. Shortcut edits
query the owning compositor schema, validate a complete reviewed draft, reject
stale writes, and take effect at next Baby Dragon session start. Workspace,
media and recovery bindings are fixed.

**Open work.** Real supported display apply, multi-output and physical input testing.
