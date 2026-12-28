# System snapshot · bd-fetch

Read a fast local system summary with compact, detailed or versioned JSON output.

`bdfetch` reads only explicitly named bounded procfs/sysfs records, PCI IDs,
and root filesystem statistics. It follows the shared bd-theme palette for
human output, with a classic distro logo side-by-side layout, but never writes settings, opens a hardware device, launches a
subprocess or uses network access.

**Preserve this.** No hostnames, usernames, addresses, serials, machine IDs,
mount source paths or process records. Unavailable data remains null; DRM
advertised modes are not active resolution or refresh. A GPU PCI name may
identify several SKUs. `--sections gpu,memory` reads only those categories.

From the parent directory, read `bd-fetch/AGENTS.md`, `bd-fetch/src/lib.rs`
and `bd-fetch/tests/snapshot.rs`. Run `(cd bd-fetch && ./scripts/check)`.
The architecture guide identifies individual collectors and rendering.
The library can feed an explicit About System page or a context adapter.

**Open work.** Broaden CPU temperature and non-AMD GPU sensors, validate on
ARM and memory-constrained hardware, measure cold startup, distinguish active
output through optional session adapters. No automatic monitoring or writes.
