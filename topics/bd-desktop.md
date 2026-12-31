# Baby Dragon desktop shell

Start at [bd-desktop](../../bd-desktop/README.md), its checks and `cargo run --locked -- --attention-preview`. The shell owns presentation and explicit effects; collaboration owns activity windows and context owns compaction.

Opt in to nested live tasks with --panel --live-tasks on the compositor socket. The manually launched task list is read-only; an explicitly compositor-launched cooperating shell receives an opt-in private control capability for task and workspace buttons. Launcher now accepts keyboard selection, configured terminal wrapping and local icon themes.

Use `baby-dragon/scripts/nested-desktop` for the private D-Bus session and
top/bottom panel, notification toast/history, status tray and local calendar.
`baby-dragon/scripts/notification-smoke` validates actual nested toast mapping
and private tray without the host display. Read-only status is default;
shared audio controls require a separate explicit opt-in. No power effects.

The launcher ranks borrowed name, generic type, keyword, category, comment and desktop ID fields using bd-search. Query edits invalidate launch previews. Quoted terms, explicit filters (e.g. `keyword:mp3 !category:Utility`) and invalid-scope rejection are covered by synthetic catalog tests.

Opt-in Now Playing controls query existing bd-player MPRIS metadata on the private session bus and validate actual owner, track and playback before user-selected methods. The private compositor control channel delivers bounded hardware media key events once. Synthetic D-Bus tests passed; actual hardware media keys remain to be verified.

The background layer renders only the explicitly reviewed shared wallpaper
identity, bounded local image bytes and fallback. Workspace OSD observes
authenticated private control state; volume feedback samples actual status,
expires, never reserves area or grabs pointer/keyboard. Only explicit
session audio-controls permit deliberate routed hardware key effects;
otherwise OSD is read-only. Use the private appearance smoke for real
bottom-center geometry and image replacement/revocation. Keyring/login
integration remains the development security contract, not host PAM changes.


The workspace overview uses the compositor's bounded authenticated snapshot
and joins display titles by stable foreign-toplevel identifiers. Four
workspace cards show logical geometry, current window states and optional
per-workspace tiling from the compositor. No window screenshot or host
capture; selecting a card/window or a move destination is a deliberate
action validated against the current projection. Open the overview with
Super+Shift+W; Escape closes it. Super+Shift+T toggles the current
workspace's layout. Floating remains the default.


Versioned `panel.json` owns presentation (panel, dock, islands or Split), edge, reservation, items, workspace count and pins. Open Settings → Taskbar
to draft, reorder, pin, reset or save explicitly. Default is one workspace;
only enabled or actually used additional workspaces appear. Theme and layout
settings are not exposed as permanent panel buttons. Fallback launch flags preserve settings;
`--panel-edge` is a temporary override. Use the compositor's actual mapped
layer and logical work-area projection; the shell never owns client
placement. The shared icon theme selects installed XDG icons, with the
existing hicolor fallback. Follow the shared UX direction for the launcher grid,
activity pill and exclusive anchored popovers; live thumbnails and true blur
remain compositor work.

**Split:** try `scripts/nested-desktop shared saved --split` or save Style → Split. Spaces left, date/notices centre, system controls right, apps and independent media mini below. Bottom-input palette sizes to results; Super+Space uses the same view. Disposable isolation and further command/system providers are future work.

**Native follow-up:** Settings reuses existing windows and suppresses duplicate starts. Bell extent and opacity share one motion sample. See bd-desktop HANDOFF and Split smoke.

**Daily volume:** one speaker/slider/percentage row; direct click, drag, wheel and speaker mute. Latest-value coalescing, exact sink identity and readback. Private Split graphical smoke exercises the real control with a disposable audio adapter.

**Runtime pass:** separate Wi-Fi, Sound, Settings and Session controls; routine Logout is direct and cancellable while apps close. Fullscreen ignores bars and only reveals shell surfaces over content on demand. The native Split defaults use the supplied Dragon wallpaper and shared Dragon palette.
