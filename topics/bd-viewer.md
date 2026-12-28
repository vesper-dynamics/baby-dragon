# Image and PDF viewer · bd-viewer

Native folder navigation, bounded image/GIF decoding and optional Poppler PDF pages.

**Preserve this.** File reading is limited to explicitly opened documents and
the current folder. Rotation changes display only, never rewrites original
files. Screenshot capture is explicit, limited to a named Baby Dragon
Wayland socket and opt-in screencopy; destination must be a new PNG.

Start in `bd-viewer/src/lib.rs`, `bd-viewer/src/catalog.rs`,
`bd-viewer/src/decode.rs`, `bd-viewer/src/pdf.rs`, and
`bd-viewer/src/geometry.rs`. Check `bd-viewer/src/exif.rs` for metadata.
Files launches Viewer using literal argv, never a shell. Run
`(cd bd-viewer && ./scripts/check)` and the documented private visuals.
PNG, PDF and captured screenshot were rendered in isolated nested sessions.

**Open work.** Physical input and portal chooser, high-refresh performance,
larger PDF raster strategy and separately reviewed lossless disk export.
