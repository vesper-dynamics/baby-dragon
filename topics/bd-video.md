# Local movie player · bd-video

Native GPUI UI, shared appearance and system libmpv for explicit local movies.
Supports Play/Pause, seeking, volume/mute, fullscreen, speed, audio and subtitle
tracks, and explicit external subtitle files.

**Preserve this.** Read only selected local files; no remote playback, auto
scan, automatic media writes, playlists or history. Only mpv FFI is unsafe.
Start in `bd-video/src/lib.rs`, `bd-video/src/playback.rs`,
`bd-video/src/backend/mpv.rs` and `bd-video/src/view.rs`.

Run `(cd bd-video && ./scripts/check)`. Isolated synthetic movie and real
nested Wayland click/play smoke passed. Software 720p rendering only; physical
audio, hardware decode, high-resolution playback and HDR still need work.
