# bd-player — music

A clean, content-first music library with contextual playback controls and an independent now-playing activity mini. Keep mature media and metadata functionality beneath the interface. Follow [bd-ux](../bd-ux/overview.md).

## Surface and controls

- The unified header holds the leading inline menu (`File`, `Queue`, `Playback`), matching folder and queue tabs with new-queue creation, contextual filter (`Ctrl+F`) and trailing window controls.
- Library folders collapse smoothly to a slim edge rail with the folder toggle on the sidebar itself so the panel stays discoverable; the track list stays the primary work surface and loads large folders off the UI thread (filename-first listing with background metadata enrichment).
- Transport, Now Playing and playback options (shuffle, repeat, mute and click/drag/wheel volume) sit in compact floating islands at the bottom, sharing one actual player and queue state across the app and desktop mini. Avoid duplicate album art, redundant track-count footers and needless idle placeholders.

## Search, queues and playback

- Search filters primarily on actual artist and track-title metadata, with filename fallback when tags are absent. Filtering to an artist or query plays through the visible results; independent queues remain available and preserve playback across tab switches.
- Moving between library browsing, selected tracks, queues and now-playing preserves scroll position, filter, selection and live playback. Music can continue while the full app recedes to an interactive mini without starting another player instance.
- Large libraries remain responsive: search, metadata extraction and list construction must not stall interaction. Verify representative synthetic libraries exceeding 32,000 tracks, keep music files read-only, and show actual playback and output state.

## Foundations

Native Wayland presentation uses `bd-gui` and `bd-theme` (defaulting to Dragon), with `rodio`/`symphonia` playback and explicit session-bus MPRIS2. Ordinary playback operates without inference.
