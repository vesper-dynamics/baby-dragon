# bd-connect — the desktop and the world around it

Integrate real nearby devices and external services into Baby Dragon with clear, native, familiar interactions. The [architecture](../architecture.md) defines ownership, [bd-ux](../bd-ux/overview.md) defines presentation, and [bd-intelligence](../bd-intelligence/overview.md) defines scoped AI access. No AI required for ordinary device use.

## Scope

| Area | Direction |
| --- | --- |
| [Phone integration](phone-integration.md) | Pair devices, share files/links, battery and optional media/notifications; evaluate independent Rust KDE Connect service |
| Removable storage | UDisks2 or established OS service for discovery, deliberate mount/eject, permissions and file import; use bd-files for browsing |
| Printing and scanning | Mature CUPS/SANE interfaces; native print/scan workflows, printer discovery, review device/job and report real outcomes |
| Bluetooth and peripherals | BlueZ and existing OS services; device pairing, status and battery; Settings owns normal user controls |
| Camera, microphone and media devices | PipeWire/portal permission boundary and actual device state; applications own playback/capture workflows |
| Nearby computers and sharing | Explicit trusted device identity, local transfer, progress/cancel and revocation; no automatic shell or filesystem access |

The shell provides compact relevant status and temporary activity islands; full device settings live in Settings or an appropriate independent app. Do not make a permanent cluttered device dashboard. Integration adapters translate domain-specific mature services into small typed interfaces; they don't replace system plumbing unnecessarily.

## Boundaries

- Discover and pair only when enabled; identities, roles and capabilities must be explicit. Revoke devices and grants, show disconnect/stale state honestly.
- Transfers show source/destination and progress; refuse ambiguous collisions; no automatic access to contacts, clipboard, messages, photos, storage or private networks. Don't expose remote input/commands or open host firewall ports by default.
- Reuse standard local IPC and replaceable service backends; preserve licensing obligations and independently test each adapter. The local AI bridge may expose a limited subset only when authorized, never the whole device.
- Test with isolated dependencies and fixtures first, then real devices with explicit device-owner consent. No hardware result or permission claim based solely on mocks. No mandatory background service just because an app launches.

Start with reliable everyday phone sharing and removable storage once the core desktop is ready; refine each device class when actual usage calls for it. The separate Vesper Linux project owns base OS driver selection and installation, while bd-connect owns the desktop's ongoing relationship with connected devices.
