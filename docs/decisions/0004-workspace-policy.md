# 0004 · Keep workspace policy separate from the desktop machinery

## Decision

Baby Dragon should be a desktop that can change. The compositor owns window
identities, Wayland state, native input, focus, visibility, output geometry and
actual placement. The layout policy chooses geometry from a bounded snapshot
of eligible windows and the logical work area; it is not a second window
manager, a copy of the compositor state, or an independent service with device
access. The policy should have a small, deterministic contract and must be
testable without a display or physical device.

Keep workspace layout selection distinct from window lifetime and normal
floating geometry. Floating is the default; changing workspace layout is a
deliberate action. A temporary tiling policy must not erase the user's saved
floating placement. Minimized, fullscreen, interactive grabs, closed clients
and moves across workspaces have explicit lifecycle rules. Reconcile logical
coordinates against the actual reserved work area, not the physical pixel
size of an output. Unsupported client or hardware capabilities are reported
or left within their supported path, not simulated with misleading protocol
advertisement.

The shell consumes a bounded compositor-owned projection. Its overview and
controls refer to exact live window identifiers, not window titles or process
names; changing workspace, moving a window, restoring or changing layout are
typed, explicit actions. Server-side policy validates current identity and
authorization before an effect. Unknown identifiers, stale requests, active
lock and incompatible interactions must fail closed. The private same-user
control path is a cooperating shell boundary, not an OS sandbox. The shell
does not issue arbitrary commands or query the host desktop.

## Evolution

A new tiling strategy, visualization or workspace preference can add a
focused policy/module and test it with synthetic layouts, while the existing
native event, rendering and window lifecycle paths remain the owners of their
concerns. Do not require plugin loading, an agent, a daemon, or a new IPC
channel merely to replace a layout algorithm. Preserve versioned private
control compatibility when adding fields, and keep any future saved policy
configuration separate from the currently authoritative session state.

## Verification

First exercise geometry and lifecycle in focused fixtures. Then run real
independent clients in a private nested compositor and verify placement,
non-overlap, work-area reservation, switching, explicit movement, toggling and
floating recovery. Finally exercise the actual overview and joined session
route. Native hardware output and secure lock/session tests are separate
acceptance gates; no host Plasma, installation or real hardware changes
are implied by nested validation.


## Initial implementation

The initial named policies are Floating and Grid. Grid picks a balanced set
of disjoint slots in the logical work area and fits a maximal compatible set
of bounded candidates against advertised size limits; other windows keep
their explicit floating/manual placement (which may overlap existing tiles). Assigned and committed geometry
are intentionally different fields so late or nonconforming client resize
responses never masquerade as completed geometry. Workspace choices are
in-memory session state: no implicit persistent config or automatic tiling
on startup. Overlay focus is cooperative layer-shell keyboard ownership,
gated by lock and active interactions; not a production lock or secure
authentication boundary.
