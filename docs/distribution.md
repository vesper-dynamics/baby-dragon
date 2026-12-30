# Vesper Linux: the distribution

Vesper Linux is an operating system built for everyday use and making things.
Baby Dragon is its native desktop, application suite and shared foundations.
The desktop should work on other distributions; Vesper should run ordinary
Linux programs. Familiar first, new capabilities where they help. No model,
account or network service is necessary to edit a file or use the desktop.

This is the initial **design and development profile**, not a release promise.

## Modern Unix userland without a compatibility cliff

The initial base is Arch x86-64 with its official package repositories,
standard glibc, filesystem layout, kernel and systemd. Continue to use pacman
rather than invent a package manager. Make modern tools the everyday
experience, not a new incompatible scripting language:

| Everyday job | Tool |
| --- | --- |
| Core utilities | uutils (Rust), with GNU compatibility retained initially |
| Find files / search contents | fd / ripgrep |
| Fuzzy selection / directory navigation | fzf / zoxide |
| Rich listing / file reading / disk usage | eza / bat / dust |
| Text replacement / JSON | sd / jq |
| Shells | Fish, Bash, Zsh |
| Terminal configuration and rescue editing | micro (ordinary shortcuts) |
| Native desktop editing | Vesper Edit; evaluate Omarchy's Plain for simple configuration editing |

Arch's base package depends on GNU coreutils, findutils, grep and other
traditional commands. Its uutils-coreutils package deliberately uses prefixed
executables (uu-ls, uu-cat, etc.). Do not replace the package-managed paths,
change /bin/sh, or inject incompatible aliases into scripts. Initial
interactive shell defaults prefer selected read-only uutils commands;
ordinary GNU commands remain available with `command ls`, absolute paths,
or any noninteractive script. Mutating commands retain the existing semantics
until fixture-based compatibility tests demonstrate safe replacement.
Use modern commands by name for workloads where semantics differ (`rg` is not
a drop-in replacement for every use of `grep`; similarly `fd` and `find`).

The live profile ships all three shells, without forcing a login-shell change:
Bash remains the boot/recovery shell. All three interactive configurations
enable fzf and zoxide locally, provide a familiar enhanced listing, use micro
as the default terminal editor and allow a user's editor choice. Zoxide stores
local directory history on deliberate navigation. No remote startup
downloads, prompts to install a framework, or automatic shell switching.
Nano, vi, Vim and Emacs are not selected by the profile. A console-capable
editor remains important if the graphical session fails. Plain should be
evaluated for ordinary GUI shortcuts, portability, theme support and blocking
editor workflows; it is not yet a bundled dependency.

Replacing GNU at the package/ABI level is a later candidate for a separate
base (including an Ur/Sandcastle experiment), after testing install/upgrade,
initramfs, service and third-party scripts. Keep the desktop portable.

## Development is a default capability

Every regular user should be able to make software with or without AI and
without having to install a compiler before building a first project:

- Rust: system Rust/Cargo, formatter, standard library source and
  rust-analyzer. Pinned toolchains for particular projects can be installed
  explicitly; the existing release builder uses its own pinned toolchain.
- C/C++: GCC, Clang/LLVM, GDB and LLDB; Make, CMake, Ninja, Meson, just and
  pkg-config compatibility through pkgconf.
- Python: Python, uv, pip and pytest. Prefer project-local virtual
  environments and locked project dependencies, not global pip overrides.
- JavaScript/TypeScript: Bun, Node.js and npm; use Bun for modern workflows
  but keep Node for software that depends on its runtime behavior.
- Git from the start, plus the terminal, Vesper Edit and Synweft. The core
  workbench remains useful without an AI provider or API credentials.

Packages come from signed Arch repositories, not downloaded shell installers.
A first project must compile in a fresh offline VM without elevated access
or first-run toolchain provisioning. More specialized SDKs and toolchain
versions remain opt-in; project dependencies may need a network connection.

## Disposable web workspaces

The desktop should make temporary, isolated web workspaces a first-class
operation, not a collection of terminal setup commands. There are two
distinct use cases:

- Browser workspaces: a fresh browser profile, with its own cookies, storage
  and downloads. Profile separation alone is not a security boundary; use
  a browser sandbox and process/filesystem isolation for untrusted sites.
- Development previews: a rootless container (evaluate Podman) with a chosen
  runtime, workspace and dependencies, an explicit localhost port and an
  isolated browser preview. No global package installation.

A native Space Manager should offer persistent named browser spaces (Banking,
Shopping, Work) alongside a New Temporary Space action. A single updated
browser installation can run independent profiles without a common writable
profile directory. Each window should identify its current space; no silent
cross-space cookies, login state, extension state or downloads. A named
space is not deleted on close; an explicitly temporary space is discarded
after its processes stop. Creation shows which directory, network policy
and ports are being granted. Host home, credentials, SSH agent, container sockets and GPU/device
access are not inherited silently. Use a reviewed Bubblewrap/Flatpak-style
policy with independent process, filesystem, IPC and network namespaces,
filtered portals and no unfiltered session bus; keep the browser's own
sandbox enabled. Internet-facing spaces should not inherit host localhost
or LAN access by default. Read-only imports and explicit export paths are
the normal data flow. No privileged containers, host network or
unauthenticated public listeners by default. A separate VM is the stronger
boundary for adversarial workloads or untrusted code requiring a kernel
boundary; a container is not a VM. Offer a dedicated, persistent banking VM
with shared folders, clipboard and device passthrough disabled by default;
guest OS and browser updates remain essential. No background launch or automatic deletion
of a saved workspace. Test isolation, local previews, stop/restart and cleanup
with synthetic projects before shipping the launcher. This is a design
direction, not an implemented sandbox or an assurance about running arbitrary
untrusted code.

## Desktop and hardware

Wayland first: bd-compositor and bd-desktop, native applications, a familiar
bottom taskbar as the target default, with optional dock and islands. The
[shared UX direction](ux-design-direction.md) governs the native apps and
shell: Material-first, familiar icons, content-first and on-demand controls.
XWayland
remains the compatibility path for applications and games that need X11;
it is not a full legacy X11 desktop session. AMD graphics first: kernel
amdgpu, Mesa/RADV, AMD firmware and microcode, tested VRR and high-refresh
output on AMD hardware. Keep Intel and virtual GPU support; detect other
hardware and report required drivers before explicitly selecting them.
Proprietary NVIDIA drivers are not a default dependency. Do not disable
another GPU merely because an AMD GPU is preferred. For installed systems,
plan regular and LTS kernel recovery entries, independent of the live image.

## Updating and recovery

Individual apps can be installed on their own. A desktop session must have
a coherent compatible compositor/shell version; a pinned app build can move
quickly without reinstalling Vesper. The Arch development build already
creates versioned split packages and a local repository snapshot.

The target is a signed Vesper package repository, promoted in coherent
snapshots after automated and virtual tests. Use full Arch upgrades, not
unsupported partial base upgrades. Distinguish a development feed and a
tested feed; allow explicit upgrades, show change summaries, offer a
known-good recovery option. A Btrfs system snapshot/boot entry is a proposed
recovery approach, not a finished rollback implementation. Preserve home
and user configuration; no automatic update or reboot is selected.

Start with disposable VM tests: boot, use the terminal in all three shells,
compile tiny Rust/C++/Python/JavaScript projects, upgrade an existing virtual
installation, boot again, and test recovery. Only then test an explicit
native hardware session. Existing Plasma sessions and real partitions are
not targets of these scripts.

See [live image](live-image.md), [Arch packages](arch-packages.md) and
[installers](installers.md) for the present implementation and boundaries.
