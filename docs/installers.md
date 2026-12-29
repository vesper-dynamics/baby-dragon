# Two installer layers

Vesper development remains independent from the host operating system.
Installing desktop applications and installing a Linux distribution are
different trust boundaries and must never share an implicit Apply action.

## Vesper Setup

[vesper-setup](https://github.com/vesper-dynamics/vesper-setup) is an
unprivileged application installer. It presents a curated list of
Baby Dragon applications, their existing display name and artwork, and a
reviewed destination. The installer works with explicitly selected built
sibling artifacts rather than unverified downloads or executable scripts.
It must show the exact selected app files and destination before an
explicit Apply. Existing foreign files and redirected paths must not be
overwritten; no system package manager, host association, autostart,
shell profile or service changes. Test against a disposable home/prefix
only. The native selector and CLI use the same reviewed plan. For example,
in the `vesper-setup` checkout after building selected siblings:

```sh
work=$(mktemp -d)
mkdir "$work/prefix"
./target/debug/vesper-setup plan --source "$(realpath ..)" \
  --prefix "$work/prefix" --profile debug --apps bd-files,bd-notes
```

This previews a selection into a disposable prefix, not the real home.
The app README documents deliberate confirmation of the exact plan digest
and the graphical selector. A future ordinary user-local target requires
explicit selection.

## Vesper Install

[bd-installer](https://github.com/vesper-dynamics/bd-installer) is separate.
It owns the proposed layout and confirmation, not the host disk inventory.
There are two reviewed plans:

| Mode | Root | Home | Log | Cache | EFI |
| --- | --- | --- | --- | --- | --- |
| New virtual disk | `@` | `@home` | `@log` | `@cache` | GPT FAT32 ESP mounted at `/efi` |
| Sibling Btrfs (preview only) | `@vesper` | `@vesper-home` | `@vesper-log` | `@vesper-cache` | existing ESP, separate reviewed boot entry |

Both use the proposed Btrfs compression policy `compress=zstd:1`.
Sibling mode must not reformat the existing file system, repartition the
disk, reuse the other installation's home by default or change boot order.
Any future shared data partition or existing home is a separate explicit
decision, because configuration from two different desktops may conflict.

A real installed guest eventually needs an actual Vesper root filesystem,
kernel and initramfs, a working systemd-boot entry, account configuration
and locale/timezone/keymap. A freshly created GPT/FAT/Btrfs regular-file
fixture exercises disk-layout mechanics; it is **not** a bootable Linux
installation merely because it has valid filesystems.

The source installer CLI exposes a full or sibling plan and an explicitly
confirmed **new disposable** image fixture. For example, in the
`bd-installer` checkout after building:

```sh
./target/debug/bd-installer --plan full /tmp/vesper-installer-review UTC us vesper
```

The plan is read-only. The fixture command requires that exact reviewed
SHA-256, a new temporary output directory and matching options. Sibling
mode is preview-only; no existing filesystem is touched. See the
[owning repository](https://github.com/vesper-dynamics/bd-installer)
for the reviewed fixture command. The generated image is explicitly
nonbootable. Real QEMU installation and boot are still pending.

## Hardware detection contract (next milestone)

Reuse the shared read-only system snapshot in [bd-fetch](https://github.com/vesper-dynamics/bd-fetch)
and compositor output discovery rather than embedding a second detector in
the installer. A compatibility report should distinguish observed, unsupported
and unknown CPU/architecture, memory, PCI GPU and current driver, UEFI and
Secure Boot, connected display modes, network/Bluetooth adapters and firmware
availability, disk layout and Btrfs volume/subvolume facts. Device detection
must not imply a driver is installed, acceleration is working, or a disk is
approved for writing. Keep disk presentation separate from the exact reviewed
target identity; do not store hardware serial numbers in public fixtures.

Start with synthetic sysfs/PCI/firmware/storage fixtures and disposable virtual
inventory; no automatic package operations, driver changes, real disk scan
or target selection as a side effect of launching the development wizard.
Physical read-only discovery and native compatibility verification remain
separate gates.

## Virtual acceptance before hardware

1. Prove plan, review, cancellation, malformed input and stale destination
   refusal with synthetic fixtures. Prove selected file writes in a
   disposable prefix.
2. Prove a new regular-file GPT/ESP/Btrfs image with mode-specific subvolumes
   in disposable storage; no loop device, physical mount, sudo, or host
   partition table. Inspect the generated regular files independently.
3. Build and boot the actual Vesper live ISO in a dedicated VM build
   environment using [the live image acceptance runner](live-image.md).
4. Exercise both installation modes in QEMU with **disposable virtual
   disks only**. For sibling mode, make a synthetic existing Btrfs image
   with a seeded root, home and EFI entry; compare them before and after,
   including untouched boot order and files. Do not share host folders,
   physical drives, USB or network passthrough.
5. On a bootable installed-system test image, use the installed-system
   gate below. Then separately verify login, graphical shell, locking,
   recovery and logout. No hardware installation before these gates.

### Installed-system boot gate

`./scripts/smoke-installed-vm` accepts a bounded absolute regular raw
GPT image and a matching OVMF code/vars pair. It pins and copies the
inputs into private storage, runs QEMU TCG with no network, host disks,
shared folders, USB, KVM, or host firmware writes, and explicitly attaches
only its own disposable writable disk copy. The QEMU guest must emit the
matching nonce/mode serial line. The input image and OVMF files are never
written.

`packaging/installer-smoke/guest-ready` and its unit are **test-only
source**, not installed in the host or live profile. Stage them deliberately
inside a future installed disposable guest as
`/usr/local/bin/vesper-installed-smoke-ready` and its one-shot service
wanted by multi-user.target; ensure the guest exposes QEMU fw_cfg, a local
TTY and a valid installed Vesper identity. The reporter requires the proper
root/home/log/cache Btrfs subvolumes, a FAT EFI mount and local getty before
emitting the nonce. It does not claim that the compositor or production
login is verified.

```sh
# Future: only after making an actual bootable installed guest image.
./scripts/smoke-installed-vm /absolute/disposable-installed.img \
  --mode full --ovmf-code /absolute/OVMF_CODE.fd \
  --ovmf-vars /absolute/OVMF_VARS.fd
```

The harness has synthetic argument, input refusal, guest cleanup and
source-unchanged tests. QEMU is not installed on the development workstation,
and the actual bootable installed guest does not exist yet. Do not interpret
a mock acceptance test or synthetic disk image as a QEMU boot. Build and test
in a dedicated virtual environment before considering real hardware.
