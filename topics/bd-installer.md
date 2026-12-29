# Vesper Install · bd-installer

Native installer plan and confirmation for disposable virtual disks only.

Start in the [installer architecture](../docs/installers.md) and the
[bd-installer README](https://github.com/vesper-dynamics/bd-installer).
The installer owns the typed plan and its review, not system discovery or
the current desktop. The full image fixture is distinct from a real
installed guest. Sibling Btrfs mode is a plan for an independent root and
home; it never mutates a live volume. No physical block device, host EFI
variable, mount, privilege escalation or bootloader installation is exposed
in this development pass. QEMU acceptance precedes any physical work.

Run `(cd ../bd-installer && ./scripts/check)`.
