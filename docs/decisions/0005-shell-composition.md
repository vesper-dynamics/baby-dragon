# 0005 · Separate shell composition from appearance

## Decision

Baby Dragon's shell is a replaceable presentation of compositor-owned
windows and services. Keep the shell's layout declarative: named applets,
their order, application IDs, edge, reservation and presentation. The
panel, dock, modular islands and Split are alternative presentations of the same projection.
They do not own process state, media state, network state or compositor
geometry. A fixed entry to configure the layout must survive removing any
optional applet. Applet visibility does not authorize its service to take
actions. A pinned application is a catalog identity, not executable text;
launch still follows the existing reviewed application plan.

The configuration lives separately from the shared appearance. Saving a
layout is an explicit action on a validated draft. Reading or previewing
one must not rewrite it. A missing or invalid layout uses safe launch
defaults without overwriting the source. An explicitly provided session
edge can temporarily override saved placement. The compositor remains the
authority for the actual work area. Shell readiness observes an actual
mapped panel, not an assumed reservation width or height. A non-reserving
dock is equally valid.

Appearance bundles describe reviewed palette, font scale, named installed
XDG icon theme and an optional bounded local wallpaper asset. Separate
stable identifiers from renderer-specific data. An import may preview
a bundle but must not implicitly install fonts, icons, executables or
system themes. Explicit application commits the supported fields together,
preserving unrelated settings. Export is new-destination-only and should
make the wallpaper portable, without relocating the user's source.
Unavailable icon themes fall back to the existing lookup path. Named
font-family switching is a separate typography contract; font scaling
already works across the suite.

## Spatial and visual contract

Follow the [shared UX design](../ux-design-direction.md): group related applets,
keep optional controls out of the way, and open surfaces toward available
screen space from the exact invoking control. Only one related shell popover
is open at a time; opening one must not rearrange unrelated targets. The
launcher supports focused search, an app grid and pinned favorites.
Split separates Spaces, information, system controls and the app dock with independent live minis. The input remains at the bottom, and results resize above it. Super+Space uses the same view; bare Super and additional command providers remain to be implemented. Motion uses shared timing and interruptible values; never wait for decorative movement.

Use neutral Dark/Light semantic roles and Material Symbols across shell and apps.
The rounded/translucent island presentation exists as an option; true compositor
backdrop blur, per-display/vertical islands, dodge-windows and live draggable
window previews remain separate capabilities. Do not advertise a thumbnail
where only window metadata is present.

## Verification

Test validation, draft/reload and stale source refusal independently of
Wayland. Exercise the actual layout editor, pinned catalog launch, mapped
panel/dock geometry, top/bottom edge and work-area changes in an isolated
nested compositor. Also verify an actual supervised session with a saved
non-reserving dock and temporary edge override. Test a full appearance
change with two independent native GPUI clients watching a private
settings file. Host Plasma, installed themes, login, and user files
remain untouched.
