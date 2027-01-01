# bd-compositor — display and session boundary

Own native Wayland composition, real output/input, windows, focus, placement, workspaces and secure session boundaries. The shell is an independently restartable client; ordinary applications remain separate. See [shell](shell.md) and [shared UX](../bd-ux/overview.md).

- Normal window movement, resize, decoration interactions, maximize, restore and edge/quarter snapping must feel familiar. Maximize/snap uses the usable output; true fullscreen covers the entire output. Non-reserving desktop HUD islands dodge only actual overlap and reveal above content at an edge; no resizing or hidden hit interception.
- Baseline Alt+Tab cycles windows; design a compact visual switcher as a distinct verified interaction (selection, release, Escape, focus restoration). Do not fabricate thumbnails; true per-window capture must isolate the selected source and be authorized.
- Wayland-native path first. Keep XWayland only as an explicit transitional compatibility option while native replacements are proven; no new X11 dependency in first-party apps. The native renderer must report actual GPU/import capabilities rather than force a misleading fallback.
- Compositor controls and privileged session/lock mechanisms remain private; [bd-intelligence local integration](../bd-intelligence/local-ai-integration.md) receives only separately granted narrow capabilities, never the unrestricted shell token. Lock/session boundaries, input and capture need real security validation.
- Reliable physical startup, output/scale/hotplug, input and graphics failure recovery; distinguish an independent shell reload from compositor restart (which may end the session). Keep reliable rollback and Plasma as development fallback until the native full session is proven. Do not run destructive physical tests automatically.

Use isolated real-client/protocol/graphical tests for normal window and input semantics. Real hardware testing verifies hardware, real lock/authentication, recovery and driver behavior. Keep an accurate current source checkpoint, clearly separating observations from future design.
