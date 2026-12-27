# Baby Dragon compositor

Start at [bd-compositor](../../bd-compositor/README.md). Run cargo run --locked -- --nested to request a separate Wayland display in an ordinary host window. It does not replace the host compositor or start clients. The private protocol test verifies toplevel and panel negotiation. Native output/session support and real graphical interoperability need testing.
