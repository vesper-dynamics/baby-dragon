# Native resource monitor · bd-monitor

Live CPU and GPU histories, RAM/swap, disk/network rates and process tree.

**Preserve this.** Intervals and counter resets must be explicit; a missing
sample is not zero. Readonly sampling, no command lines, IPs or environments.
Never signal PID-only targets, strangers or protected processes. An immutable reviewed,
same-user pidfd-bound TERM request is the only explicit effect.

Read `bd-monitor/src/lib.rs`, `bd-monitor/src/counters.rs`,
`bd-monitor/src/processes.rs`, `bd-monitor/src/terminate.rs`, and
`bd-monitor/tests/metrics.rs`. Reuse bd-fetch and bd-process boundary.
Run `(cd bd-monitor && ./scripts/check)`; optional private virtual
`(cd bd-monitor && ./scripts/visual-smoke)`. Actual aggregate sample check
prints counts only, and the termination test uses one synthetic child.

**Open work.** Additional GPU/thermal adapters, long-running resource
measurements, physical input, disk/network histories and accessibility.
