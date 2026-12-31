# Baby Dragon · handoff

Updated 2026-12-31.

## True now

- Goal: a working distribution with this desktop by mid-January 2027, reached by
  living in it while AIs update it.
- The desktop runs on the development workstation (one 3440×1440 screen) from a spare text
  console with `~/bd-dev session`. Real use has confirmed sound, log out, smooth
  animation and Settings growing out of quick settings.
- `~/bd-dev` updates live programs as whole, restorable sets. A failed build or
  check changes nothing. See [live updates](docs/development-overlay.md).
- [revisions.toml](revisions.toml) records the commit of all 39 sibling
  repositories that belong together.
- Installed `bd-*` packages are older and serve as the fallback. Leave them alone.

## Broken or untested

- No Bluetooth pairing. No screen lock until `swaylock` is installed, and it is opt-in.
- One monitor only. Hotplug, suspend and resume are untested.
- The installer writes test images only; no live image has been built or booted.
- The greeter, lock and polkit projects are fixtures. Log in from a text console.
- No known-good set is saved until the user runs `~/bd-dev good`.

## Next

1. Bluetooth pairing in Settings.
2. `bd-testkit`: one home for the nested-session test code each app now copies.
3. One shared title bar with dragging in bd-gui, replacing each app's version.
4. Checks that reject copied code, as `./scripts/check` now does for rules.
5. Screen lock and suspend in daily use, then a live image booted in a VM.

Wider plans are in the [roadmap](ROADMAP.md).
