# Native graphical applications

Share GPUI window setup and visual roles across desktop views. Start with the [framework guide](../../bd-gui/README.md#build-a-native-application).

Start at `bd-gui/src/lib.rs`. Run `./scripts/check` from bd-gui. A button carries a label and visual state. The application supplies actions, keyboard routing and lifecycle. Keep GPUI out of editor, Git and collaboration APIs.

Exercise the real consumer with `synweft/scripts/window-test.py` as described in the [window guide](../../synweft/README.md#verify). Inspect both [wide and compact views](../../synweft/docs/interface.md). Record backend, scale and whether testing used a physical display.

For custom chrome, check `client_window`, `resize_grips` and `panel_widths`. Synweft draws window actions only after GPUI reports client decorations on Linux. Check the negotiated frame on a normal desktop window. A background layer verifies painting only.

For new apps or a future desktop shell start with the [foundation contract](../../bd-gui/docs/foundation.md). The headless check exercises real GPUI layout, native-input callbacks and deliberate keyboard actions; desktop layers are explicit requests, not a compositor.

Material Symbols Rounded, shared Shape/Density and hover/selection/focus
state rules live here. HeaderMenuState supports the left inline hamburger;
keep a draggable header and adjacent sidebar/menu control. Use the design
contract and verify a real consumer before changing component geometry.

Shared action registry, virtual list, modal scope, local drag intents and
scrollbar live in bd-gui. The optional document feature wraps bd-editor's
bounded native session. Run the private gallery via
`cargo run --locked --features document --example gallery -- --headless`.
Real private AT-SPI Unicode/multiline text, caret moves, disabled semantics
and action activation now pass. Shared keyboard focus and native preedit
semantics tested; physical IME, Orca speech, pointer and application-specific
accessibility remain to verify. Run `./scripts/accessibility-smoke` in bd-gui.

Shared palette and font-scale sync watches the settings file off the render thread and requests
native repaint for every open window. The two-process private Wayland smoke
test verifies automatic repaint after an explicit selection. Shared text and document geometry scale; application-specific fixed pixel labels and terminal fonts are not automatically scaled.

Shared timing and interruptible scalar transitions live in `src/motion.rs`; consumers use display-frame requests only during motion, respect GPUI reduced motion, and do not delay keyboard actions. The Split shell uses this foundation for its information and media islands; other apps should adopt the same principles without inventing competing timing conventions.
