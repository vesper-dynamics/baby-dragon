# bd-player — music

A clean, content-first music library, with smooth contextual playback and an independent now-playing activity mini. Keep mature media and metadata functionality beneath the interface. Follow [bd-ux](../bd-ux/overview.md).

- Library and search are the main sheet; folders can collapse/expand naturally. Search is based primarily on actual artist and track-title metadata. Filename fallback is useful when tags are absent; do not arbitrarily prioritize parent folder or album. The user can filter to one artist and continue playback through the selected visible results; independent queues remain available.
- Transport, Now Playing and optional playback choices are contextual islands, not a permanent wall of buttons. Use familiar play/pause, skip, seek, volume, current identity and meaningful progress. Keep one actual player/queue state across app and desktop mini. Avoid duplicate album art, redundant success feedback and needless status labels.
- Moving from library browsing to selected track, queue or now-playing view is a continuous transformation of the work surface, not a disconnected page. Preserve library position, search, selection and live playback. Music can continue while the full app recedes to an interactive mini, expanding/detaching without starting another player instance.
- Large libraries remain responsive: search, metadata extraction and list construction must not stall interaction. Verify representative synthetic libraries exceeding 32,000 tracks, not personal music files. Preserve files read-only for player tests, and show actual playback/output state.

Acceptance: real playback controls, artist/title search and queue progression, large-list responsiveness, smooth contextual transitions, compact/expanded state continuity, keyboard access and no unwanted mutation of music. Reuse existing implementation and shared GUI/media controls.
