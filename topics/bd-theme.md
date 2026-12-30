# Theme · bd-theme

Provide stable visual roles independently of the renderer.

Theme::ALL lists fifteen stable identities, including monochrome. Vesper remains a terminal identity; neutral Dark and Light are the new shared graphical defaults. resolve(true) yields Mono. colors returns optional indexed foreground, background, selection, accent, highlight, muted and alert values. A renderer supplies typography and emphasis.

**Preserve this.** Keep saved lowercase theme identifiers stable. Monochrome must convey selection and errors without color. Never overwrite the saved theme to satisfy a temporary environment override.

From the parent directory, open `bd-theme/AGENTS.md`, then `bd-theme/src/lib.rs` and `bd-theme/src/settings.rs`. Check with `(cd bd-theme && ./scripts/check)`.

**Open work.** Check light and dark palette contrast on physical terminals with remapped palettes and in monochrome.

Use `bd-theme/src/roles.rs` for stable names, runtime switching and paint roles. FocusMatch combines focus and underline. Resolve monochrome at draw time.

Use `bd-theme/src/design.rs` to resolve 30 roles, `bd-theme/src/color.rs` for downgrades or contrast and `bd-theme/src/files.rs` for optional JSON or TOML overrides. `paper` is a light Design. Keep all saved Theme identifiers stable. Test changes with `bd-theme/examples/dusk.toml` and gallery reload.

For focused validation, use State::role. Check editor and emphasis overrides in `bd-theme/src/files.rs` with the files feature.

The optional settings feature owns the shared palette and optional bounded UI font scale (80–150%) at
`~/.config/baby-dragon/settings.json` (honors XDG_CONFIG_HOME). Explicit locked
atomic writes preserve other JSON fields; invalid settings never reset the app. Legacy palette-only documents remain valid. Reviewed wallpaper stores an absolute
local file identity and dimensions, or explicit Default; a stale/replaced file
is rejected and the renderer falls back rather than trusting the path.


Appearance bundles apply palette, font scale, reviewed wallpaper and named
installed XDG icon theme in one checked atomic replacement. Import and
export are owned by bd-settings; existing apps watching the shared
appearance repaint without reloading their documents. Named font-family
switching and installing icon themes remain separate work.
