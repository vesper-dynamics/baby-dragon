# Native runtime interaction · bd-desktop and bd-compositor

The usable native session is a local development overlay; see
[Live development without packaging](../docs/development-overlay.md).
Physical testing demonstrated physical spare-VT startup, ordinary sound, logout and snapping.

**Invariants.** One Settings window. Super+Space and dock Apps toggle the same
compact, bottom-origin launcher with immediate typing focus. Familiar direct slider with click,
drag, wheel and speaker mute; latest value coalesced against exact sink
identity, confirmed by real readback. Separate Wi-Fi, Sound, Settings and
Session icons; Wi-Fi, Sound and Session share one unified Quick Settings
popup and the gear opens Settings. Logout requests normal
app closure directly and remains cancellable while waiting; power off and
restart still ask for confirmation.

Split defaults to nonreserving, per-edge dodge. Floating windows leave an island
visible unless their committed geometry covers its interactive region; transparent
gaps do not count. Maximize and snapping can fill the entire output when no
other surface reserves space. Hidden islands do not intercept ordinary input;
edge reveal and an open popover temporarily keep the corresponding island above
content without resizing windows. True fullscreen always covers the whole output.
Explicit reserve remains available for conventional fixed panels. X11 transient controls
remain visible over their own fullscreen app. The native product appearance
uses the supplied sleeping Dragon 4K wallpaper and shared black/blood-red
palette without persisting choices.

**Verification.** bd-desktop scripts/daily-driver-smoke --split and
--split-default: real private graphics, input, volume fixture, independent
unified popover, Connectivity page, Settings singleton, app focus, snap/restore,
shell restart and default art. bd-compositor scripts/vlc-fullscreen-smoke:
actual VLC synthetic video, F11, full output and overlay reveal. Ordinary X11 apps now have compositor titlebar buttons and snap/restore drag;
actual isolated VLC and xmessage tests passed. Motif opt-out, fullscreen and
override-redirect windows do not get duplicate frames. Live testing confirmed physical VLC video/audio, true fullscreen and edge reveal on
December 31. Secure locking and managed login/logout remain separate requirements.

Alt+F4 gracefully closes focused ordinary and fullscreen X11 windows. Oversized
auto-resizing windows fit the work area and keep titlebar actions reachable,
including after restoration. Private VLC smoke supports --hevc10, a synthetic
1920×1040 Main 10 clip with software decoding; normal physical VLC playback now works; actual hardware decoder selection has
not been independently measured. Fullscreen dock context menu close passed.

The native backend advertises DMA-BUF v4 default feedback for the actual DRM
render node and renderer-importable formats, falling back to v3 when device
identity cannot be established. Protocol feedback tests pass; Live testing confirmed normal VLC playback after
the native feedback correction (decoder selection not independently measured). Private split-dodge-smoke checks floating overlap and
transparent gaps, independent top/bottom reveal, full-output maximize, half/quarter
snap and unchanged window geometry during temporary reveal.

The Split dock magnifies the hovered icon and its immediate neighbors, keeping
click targets and surrounding layout stable. Motion settles and honors reduced
motion. Grouped windows show actual titles, state, and icon cards above the dock;
hover does not steal keyboard focus. Click promotes to the actionable picker,
with direct activation/close and Escape dismissal. Right-click retains separate
context actions. Genuine per-window thumbnail capture is future work; never use
cropped output or fabricated thumbnails. Private dock-motion-smoke and
group-picker-smoke exercise real pointer motion, focus, close, and dismissal.
