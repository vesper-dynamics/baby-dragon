# Baby Dragon compositor

Start at [bd-compositor](../../bd-compositor/README.md). Run cargo run --locked -- --nested to request a separate Wayland display in an ordinary host window. It does not replace the host compositor or start clients. The private protocol test verifies toplevel and panel negotiation. Native output/session support and real graphical interoperability need testing.

Nested implementation now includes placement/restore, four workspaces, validated XDG popup grabs, foreign-toplevel list, optional launcher/terminal shortcuts and cursor rendering. Private protocol tests cover actual buffer lifecycle and window state; graphical and hardware session verification remain outstanding.

Optional cooperating shell control is separate from the normal Wayland socket. Isolated virtual KWin rendering and private window/workspace controls passed via scripts/nested-smoke in the map.
