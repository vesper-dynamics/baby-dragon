# Private desktop portal · bd-portal

XDG portal implementation backend for shared Settings and reviewed native
file or folder choices on an explicitly selected Baby Dragon Wayland display.

**Preserve this.** Backend accepts only the designated private session bus.
Per-request ownership and cancellation are enforced. Return approved
absolute URI choices only after explicit review with fresh identity;
the chooser never writes a file. Never advertise ScreenCast before trusted per-request consent, compositor-side
source/lock revocation, and restricted application PipeWire remotes are verified.

Start at [the repository](../../bd-portal/README.md) and run
`(cd bd-portal && ./scripts/check)`. Optional visual smoke uses private bus,
synthetic home and virtual Wayland. In the map, `./scripts/portal-frontend-smoke`
uses the real installed freedesktop frontend with private portal settings,
OpenFile and Request.Close, no approved file. In an explicitly opted-in
nested session use `./scripts/nested-suite shared bottom --portal`.

The private `scripts/screencast-smoke` fixture transfers actual synthetic
nested compositor frames through PipeWire to an independent consumer; denial
creates no node and revoke/approver EOF removes it. No public ScreenCast
interface is advertised.

**Open work.** Actual physical chooser input, sandboxed document export,
trusted screen-sharing consent, per-application stream permissions and lock binding;
never replace the host KDE portal during development.
