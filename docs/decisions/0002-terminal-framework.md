# 0002 · Shared document and dashboard applications

**Accepted for development · 2026-12-17**

A short prompt, an editor and a system monitor need different event loops. They can share cells, input policies, stable identities and headless tests. The original [handoff](../bd-ui-handoff.md) required real public-API consumers of both workloads.

## Ownership

- Keep Ratatui interoperability and headless composition in bd-ui. Give applications a choice between one-shot panels, reusable surfaces and a message-driven session. Keep terminal I/O, signals and device recovery in bd-terminal. An application owns the lease.
- Parse intent in bd-cli. Resolve semantic styles in bd-theme. Keep search indexed by UTF-8 bytes in bd-search. No shell, model or application runtime is required by the UI library.
- Keep the replicated command buffer in bd-editor. A separate persistent tree supports larger host-ordered documents and multi-hunk human or assistant proposals. Host authorization remains explicit. The large backend uses global chronological undo. It does not provide decentralized peer merge.
- The application adapts a snapshot to the UI line interface. This avoids a dependency in either direction between bd-ui and bd-editor. The host translates all view positions after each accepted delta, including undo and redo.
- A session repaints on demand. The default surface has a checked per-grid cell budget. It compares complete rows and reuses encoded output. An explicit row repaint path and cached application panels permit narrower work. Per-cell terminal patches and automatic dependency tracking remain outside this contract.

## Evidence and tradeoffs

Exercise [UI contracts](../../../bd-ui/tests/framework.rs), [document replay](../../../bd-editor/tests/document.rs), [two-pane editing](../../../bd-showcase/src/editor/tests.rs) and [process focus](../../../bd-showcase/src/dashboard/tests.rs). Run the [archive test](../../scripts/downstream-test.py) and [foreground test](../../scripts/handoff-test.py) after building release applications and both Weft profiles.

The viewport avoids reading the entire document. Very long logical lines still cost linear time. History retention is bounded by transaction count and externally held snapshots can extend lifetimes. The benchmark describes one Linux host and excludes device I/O. Before stabilization, test physical terminals, screen readers, remapped palettes, multiplexers, SSH and cancellation under sustained input.
