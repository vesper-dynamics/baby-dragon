# Baby Dragon compositor

Start at [bd-compositor](../../bd-compositor/README.md). Run cargo run --locked -- --nested to request a separate Wayland display in an ordinary host window. It does not replace the host compositor or start clients. Native single-output support is implemented behind the drm feature; physical rendering, input and VT recovery need testing.

Nested implementation now includes placement/restore, four workspaces, validated XDG popup grabs, foreign-toplevel list, optional launcher/terminal shortcuts and cursor rendering. Private tests cover actual buffer and window lifecycle; physical input and VT recovery remain unverified.

Private shell control is separate from Wayland. Run the map's `./scripts/nested-smoke` for virtual KWin rendering and window controls.

Use `./scripts/native-desktop --build` to compile and preserve a native-feature binary without activating hardware. From a separately logged-in spare text VT, `./scripts/native-desktop --run` starts the experimental DRM/KMS desktop and private session bus. Optional `--device /dev/dri/cardN --connector DP-3` selectors. Do not run on the active Plasma VT; no greeter entry or system installation.

Private protocol tests now prove exact clipboard, primary selection and drag payload transfers across independent clients, and safe cancellation. Explicit `--screencopy on` advertises one-shot screenshots to that session only; off by default. Run `./scripts/screencopy-smoke` in the map to test exact full/cropped and cursor pixels in isolated virtual KWin.

Headless `--describe-shortcuts` / `--validate-shortcuts FILE` define and
validate the nine editable user-facing global bindings. Explicit
`--shortcuts FILE` loads them at startup without weakening fixed workspace,
media or VT recovery paths. The Control Center saves a reviewed complete map;
a new session applies it. The private ext-session-lock fixture verifies
simulated presentation/abandonment, but runtime advertisement is disabled
until real host blank-frame presentation and authentication are proven.

Native pointer constraints/relative input use true libinput deltas;
absolute-only nested Winit does not advertise them. XDG activation checks
seat, recent legitimate input, focused source, one-shot expiry and workspace.
Idle notify v1/v2 and mapped visible inhibitors are independent of lock,
DPMS or suspend, which remain gated. Nested `--scale` accepts bounded
1–3 rational 120ths, verifies viewport/logical geometry/physical capture;
native scaling, scaled XWayland, mixed outputs and async tearing are not
verified. Run `(cd bd-compositor && ./scripts/scale-smoke)` for physical/logical output and panel reserve in a private virtual compositor. Layer rendering uses mapped geometry and Overlay remains above
fullscreen; Top/background do not.

Session-local `--input-profile PATH` sets real XKB layouts, variants/options
and repeat. Optional mouse acceleration is native-only; nested validation
rejects it. Actual private Wayland keymap, group switch and repeat smoke
passed. The Control Center exports reviewed new profiles.

Headless `--list-outputs`, `--validate-output-layout PATH`,
`--plan-output-layout PATH` and `--list-controllers` expose read-only topology
and evdev capability planning. See [output topology](../../bd-compositor/docs/output-topology.md).
Stable connector ID survives simulated card renumbering, with tested logical
placement, mixed-scale rotation, pixel transforms and hotplug reconciliation.
Native `--output-id ID` selects a single connector instead of card/connector
selectors; there is no multi-monitor scanout, dynamic modeset, controller
routing or per-output native scaling yet.

Workspace-local Grid tiling defaults off; overflow
stays floating. Super+Shift+T toggles tiling, Super+Shift+W requests overview.
See [workspace policy](../docs/decisions/0004-workspace-policy.md) for
placement, state and authenticated control boundaries.
