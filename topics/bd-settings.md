# Control Center · bd-settings

Native shared appearance and explicitly reviewed Linux service controls.

**Preserve this.** No silent host mutations. Settings drafts are distinct from
applied values; stale service identities are refused. Display settings are
checked startup choices, never changes to the current Plasma or KMS session.

Start in `bd-settings/src/lib.rs`, `bd-settings/src/model.rs`,
`bd-settings/src/backend.rs` and `bd-settings/src/display.rs`. Run
`(cd bd-settings && ./scripts/check)`. All nine headless fixture pages pass. Private Wayland Input page mapped,
with actual headless compositor validation and new-file-only export.

Appearance applies the bounded shared font scale and palettes. Wallpaper
preview accepts a reviewed local PNG/JPEG/WebP with exact identity; Apply or
Default explicitly updates the shared preference. Shortcut edits
query the owning compositor schema, validate a complete reviewed draft, reject
stale writes, and take effect at next Baby Dragon session start. Workspace,
media and recovery bindings are fixed. Super+Shift+W (overview) and
Super+Shift+T (tiling) preserve the existing editable shortcut namespace. Input exports an explicitly reviewed
new JSON profile for XKB layouts, variants, repeat and optional native-only
mouse acceleration. Use `--input-profile /absolute/file.json` at deliberate
session startup; no current seat change or overwrite.

**Open work.** Real supported display apply, multi-output and physical input testing.


The Bundles page previews strict version-1 local appearance manifests,
including one bounded sibling wallpaper or the default background. Apply
commits the reviewed palette, scale, wallpaper and installed XDG icon theme
atomically; stale review or changed files refuse. Export creates a new
directory and portable wallpaper copy. The shipped Vesper Dusk sample
contains approved art; preview before applying. No theme/font installation.

Taskbar settings embed the bd-desktop layout editor. Save taskbar is explicit;
its saved versioned layout is observed live by the desktop.
