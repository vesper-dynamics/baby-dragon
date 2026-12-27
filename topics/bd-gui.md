# Native graphical applications

Share GPUI window setup and visual roles across desktop views. Start with the [framework guide](../../bd-gui/README.md#build-a-native-application).

Start at `bd-gui/src/lib.rs`. Run `./scripts/check` from bd-gui. A button carries a label and visual state. The application supplies actions, keyboard routing and lifecycle. Keep GPUI out of editor, Git and collaboration APIs.

Exercise the real consumer with `synweft/scripts/window-test.py` as described in the [window guide](../../synweft/README.md#verify). Inspect both [wide and compact views](../../synweft/docs/interface.md). Record backend, scale and whether testing used a physical display.

For custom chrome, check `client_window`, `resize_grips` and `panel_widths`. Synweft draws window actions only after GPUI reports client decorations on Linux. Check the negotiated frame on a normal desktop window. A background layer verifies painting only.

For new apps or a future desktop shell start with the [foundation contract](../../bd-gui/docs/foundation.md). The headless check exercises real GPUI layout, native-input callbacks and deliberate keyboard actions; desktop layers are explicit requests, not a compositor.
