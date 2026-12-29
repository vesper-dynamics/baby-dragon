# Vesper Linux live image (development)

Vesper Linux is the Arch-based distribution; Baby Dragon is the desktop and userland. The development profile is not a new kernel or installer. The profile
combines the upstream Arch x86-64 kernel, firmware, Mesa, networking, audio,
fonts and the desktop and independent Baby Dragon applications. The boot environment is
disposable, and includes both BIOS and UEFI boot profiles. Secure Boot signing
is not implemented: use a disposable VM without Secure Boot for the first boot,
not a change to an existing machine's firmware configuration.

## Modern userland and development tools

The default package profile includes the modern shell tools, Fish/Bash/Zsh,
uutils alongside GNU compatibility, a micro recovery editor and complete
Rust, C++, Python and JavaScript toolchains including uv and Bun. See the
[distribution design](distribution.md) for the compatibility boundaries and
planned upgrade/recovery model. This profile is not yet boot-tested.

## Build in an isolated Arch environment

Use a dedicated current Arch x86-64 build VM with the official repositories,
current Arch keyring, archiso (with unprivileged build support), its required
tools, and the package build prerequisites in [Arch packages](arch-packages.md).
Use Arch-built artifacts, not arbitrary distribution-specific binaries.
The source checkout and its pinned sibling projects are required;
an existing older package directory is intentionally rejected.

From the map checkout as a regular user:

```sh
./scripts/package-arch target/arch-live-source
(cd target/arch-live-source && makepkg)
./scripts/check-arch-packages target/arch-live-source
./scripts/prepare-live target/arch-live-source target/live-dev
./scripts/build-live target/live-dev
```

Choose new output directories for each attempt; the scripts do not clean old
snapshots. The profile generator copies only Archiso's installed boot assets
with a minimal local-boot initramfs recipe, not its root-login, SSH or cloud-init configuration.
It verifies the package group, version and source manifest, creates a local
package database, hashes the copied archives and databases, and sets a dedicated
package cache and build keyring. Only the local development repository is
unsigned; the official Arch packages require valid signatures. The stage's
local repository is not included in the live system's pacman configuration.

The builder refuses root execution and checks subordinate UID/GID namespace
support before invoking Archiso; it does not call sudo, install packages on the
host, change the host's trust store or write a USB device. If subordinate
namespaces cannot be created, build inside a dedicated Arch VM where rootless
Archiso is supported. The output, when successfully built, is in
`target/live-dev/out/`. Building is not proof of bootability; verify in a VM.

## First boot (VM, no hard disks or networking)

Attach only the resulting ISO as a read-only virtual optical disk. Use a
virtual GPU, at least 4 GiB RAM (8 GiB recommended), and 4 virtual CPUs. Do
not add a physical disk, USB passthrough, shared filesystem, or network until
the initial smoke has passed. QEMU is one option, using its software
acceleration and standard virtual GPU, with no writable virtual disk:

```sh
qemu-system-x86_64 -machine q35,accel=tcg -cpu max -m 8192 -smp 4 \
    -vga virtio -nic none -boot d -cdrom /absolute/path/to/vesper-linux.iso
```

Actual virtual DRM rendering may require a different virtual graphics
configuration; the command has not yet been exercised. Repeat in a UEFI VM.
The live image does not automatically mount installed disks or install an OS.

For an automated **userspace-only** smoke, use the new QEMU runner with the
actual ISO generated from this profile. It uses software emulation only,
no display connection, network, guest hard disk, passthrough, or writable
host firmware. The guest emits a unique serial marker only when requested
via QEMU fw_cfg and the local login service is running.

```sh
./scripts/smoke-live-vm /absolute/path/to/vesper-linux.iso
./scripts/smoke-live-vm /absolute/path/to/vesper-linux.iso \
    --ovmf-code /path/to/OVMF_CODE.fd --ovmf-vars /path/to/matching/OVMF_VARS.fd
```

OVMF code is opened read-only; variables are copied into a temporary
guest-local file. Select the matching firmware/template pair from the
installed OVMF package. The timeout defaults to five minutes; the test
always terminates its own disposable guest. A marker verifies local live
userspace and getty readiness, not GUI rendering, authentication or input.
The mock runner tests BIOS/UEFI argument construction, marker detection,
cleanup and failure handling; no real ISO or QEMU boot yet exists.

## Session and recovery contract

- The local, unprivileged `dragon` account is logged in on tty1 and tty2 only.
  Both it and root have locked password authentication. There is no SSH
  service, passwordless sudo, automatic partitioning or installer.
- Only tty1 automatically attempts the native compositor, with no VRR,
  XWayland or screenshot opt-in by default. The launcher requires the
  live-image marker, mounted Archiso boot media and a real local text VT.
- Ctrl+Alt+Esc exits the compositor. A failure returns to the live shell, not
  a restart loop. Ctrl+Alt+F2 reaches the independent local recovery console;
  return with Ctrl+Alt+F1. Retry on tty1 using `baby-dragon-live`.
- The native desktop still has its own foreground/session checks. All apps
  use ephemeral home storage unless someone deliberately attaches and
  chooses other media. NetworkManager, PipeWire/WirePlumber and GPU drivers
  are included; their functionality needs first-boot checks.

## Acceptance checklist

Boot BIOS and UEFI without exposing a host disk, confirm a non-root foreground
DRM session, desktop panel and launcher, open and drag a terminal, Files,
Monitor, Player and Synweft; test keyboard/mouse, GPU rendering, exit to console,
relaunch, and power off the guest. Then exercise audio, networking, clipboard,
XWayland, screenshots, fallback modes, multi-output and screen locking
separately. A successful VM boot precedes real-hardware testing. The live image
is not ready for installation or release until these checks are complete.


The two [installer development tools](installers.md) are separate from the
live profile. An installed-system QEMU acceptance runner and test-only guest
reporter exist separately; they are not installed or enabled in this live
profile. The live image remains explicitly non-installing until actual
virtual full-disk and sibling installation acceptance has passed.
