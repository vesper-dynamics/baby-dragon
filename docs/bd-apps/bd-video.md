# bd-video — video

The picture is the work surface, in a normal or full-screen window. Controls emerge only when the person interacts with playback, with the same original, clean visual language as the rest of Baby Dragon. [bd-ux](../bd-ux/overview.md) defines shared interaction and motion.

- A single content-first viewer. Show contextual floating transport, seek/timeline, volume, playback options and necessary navigation. Controls are anchored to their purpose, appear naturally and recede while watching; retain them while paused, dragging a control or interacting with a menu. Keep video geometry stable.
- Menus use familiar concise labels, current state/value and a clear route to choices (subtitles, audio tracks, playback speed). Avoid repetitive words or permanent control rows. Fullscreen means the entire output, with HUD revelation only when intentionally needed. Double-clicking the picture changes fullscreen; the wheel adjusts volume or seeks when over the timeline. Subtitle file selection belongs with the subtitle options.
- The media is one continuous object; controls, immersive presentation and other related views are transformations of it, not separate disconnected pages. Preserve playback position, selected tracks, rate, volume and focus across transitions.
- Real native Wayland playback is the goal; use mature media libraries underneath. Do not disguise unsupported output or decoding. Verify normal audio level, output selection, actual video, seek, subtitles, input/focus, fullscreen/restore and graceful close.
- The video surface and contextual controls work without a model. An external integration sees only explicitly authorized playback state/actions, not unrelated media or private screen content.

Use real private synthetic media fixtures for tests; do not alter the user's media. Reuse existing player functionality and shared visual/interaction primitives.
