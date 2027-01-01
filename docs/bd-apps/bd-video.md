# bd-video — video

Video is a native, content-first player. The picture is the work surface, whether windowed or fullscreen. Opening a file is a single clear action; once loaded, the media itself takes the space.

## Surface and controls

Contextual control islands bring related actions together around the picture, following the [shared UX](../bd-ux/overview.md).

- The leading upper island contains the file identity, open action and menu; window controls occupy a separate trailing island.
- The timeline sits above the lower controls, with elapsed time and duration at its ends.
- Volume and mute sit together on the left, transport in the centre, and fullscreen on the right.

The islands reveal naturally when interacting and recede smoothly while watching. Controls remain available while paused, seeking or using a menu. The movie retains its geometry throughout.

## Playback and interaction

Clicking the picture plays or pauses; double-clicking toggles fullscreen without changing playback. The wheel adjusts volume over the picture or volume slider and seeks over the timeline. Fullscreen fills the output, with desktop HUD controls revealed only when needed.

Menus present concise actions and current values. The audio menu reflects the movie's actual tracks, with meaningful names and language or channel information where available. Playback starts on the selected default audio stream, or an available stream when no default exists. Subtitle selection and opening a separate subtitle file belong in one submenu. Playback speed is a contextual option rather than a permanent control.

A movie remains one continuous object across views and presentation changes. Playback position, tracks, rate, volume and focus remain associated with that object.

## Foundations

Native Wayland presentation uses the shared graphical and theme foundations. Media decoding and playback are separate from the interface, allowing the media engine to evolve independently. Ordinary playback operates without inference; intelligence can work with the activity through [native integration](../bd-intelligence/local-ai-integration.md).
