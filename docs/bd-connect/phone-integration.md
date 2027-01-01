# Phone integration

Part of [bd-connect](overview.md), the desktop's device integration area.

I want ordinary people to connect their phone to Vesper without fighting the computer. Pair it, send photos/files or links, see its battery, find it and optionally receive notifications or control media. Import photos and files using ordinary filesystem tools. Keep phone data separate from web spaces and do not automatically read contacts, clipboard, messages or private photos.

## Implementation direction

The existing [COSMIC community Rust KDE Connect implementation](https://github.com/cosmic-ext-orbit/kdeconnect) is a promising backend. Its workspace separates the network/protocol core, daemon, IPC bindings and COSMIC applet. The [daemon manifest](https://github.com/cosmic-ext-orbit/kdeconnect/blob/master/kdeconnect-service/Cargo.toml) identifies a standalone GPL-3.0-only executable with Tokio, zbus, Rustls via the core, and Wayland clipboard support. The [daemon startup](https://github.com/cosmic-ext-orbit/kdeconnect/blob/master/kdeconnect-service/src/main.rs) exposes its session D-Bus service independently of the applet. Its GPL client also exposes D-Bus device, pairing and transfer operations. No direct libcosmic GUI dependency in the core or daemon manifests. Runtime independence, protocol compatibility, security and compositor clipboard support are not yet verified.

Package the daemon as an independent GPL service, keeping its license, notices, source and applicable build/distribution obligations intact. A small independently implemented MIT `bd-connect` D-Bus adapter can expose a typed and bounded interface to our GPUI phone panel, bd-settings, bd-desktop and bd-files. Do not statically incorporate the GPL client or core in an MIT-only application. Process separation is not by itself a universal licensing rule; verify that the programs remain genuinely independent. Keep the backend replaceable, and use the existing KDE Connect mobile apps instead of requiring a new phone client.

## First increment

- Phone page in Settings: local device discovery on a deliberately enabled trusted network, explicit pairing confirmation at both ends, device name/battery/reachability, disconnect and revoke.
- Share files/URLs explicitly to a selected paired device. Review inbound destination, reject collisions and ambiguous paths, show progress/cancellation.
- Browse a paired phone's exposed storage only on demand with explicit mounting and cleanup; do not silently import photos or sync files. USB MTP/PTP import is a separate useful baseline. Treat iOS capability as distinct; test actual supported features per platform rather than promise Android parity.
- Notification, SMS, contact and clipboard plugins disabled until explicitly enabled per device. Remote command execution and remote input disabled by default; no general access to the shell or filesystem. Never open firewall ports or autostart a service just because an app launched.
- Panel status and notification integration, using existing bd-gui and bd-theme without KDE Plasma or Qt UI.

Test the independent service with a private bus/network namespace and synthetic identity. Verify discovery, pairing approval/refusal, stale device state, revocation, actual file transfer integrity, cancellation, and no host service conflict. Existing KDE Connect implementations use the same network ports; don't simultaneously register a competing daemon against the real host. A real phone trial is deliberately separate. Clipboard and media permissions need real compositor testing. No phone daemon, pairing or data transfer is part of the current Vesper build yet.

## Reuse policy

System76's [licensing policy](https://github.com/pop-os/pop/blob/master/LICENSING.md) distinguishes GPLv3 applications, MPL-2.0 libraries such as libcosmic, and widely reusable MIT/Apache-2.0 libraries such as cosmic-text. Reuse mature code with its actual license and notices. Prefer independent services and well-defined standard IPC for copyleft components, integrate compatible permissive code directly when useful, preserve source obligations for covered MPL files, and avoid copying GPL implementation code into an MIT-only crate. Check every crate and distribution artifact, not just the top-level repository label.

Use this approach for other ordinary desktop functions: CUPS printing, SANE scanning, PipeWire audio/video, BlueZ, removable storage and established applications. Replace implementations later when it adds value. Keep the user-facing experience native and cohesive. See [desktop](../bd-desktop/overview.md) and Vesper Linux installer image.
