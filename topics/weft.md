# Weft

Run a persistent Brush shell with a collaborative prompt and optional assistance.

For `/configure` read [settings effects](../../weft/docs/interfaces.md#edit-and-save-settings). Use `modal-settings` for row previews and `modal-input` for publication. Run `python3 scripts/ui-test.py` after building. For Tab use the `completion` and `keys` topics. Weft supplies candidates and bd-editor decides when Enter chooses. For the status during native resize run `scripts/graphics-test.py` with the optional screen checker. For request progress use `stream` and the scripted replay.

Start in `weft/docs/decisions/0021-guided-planning.md` for local file procedures, bounded generation recovery and host display of measurements. Use `planning`, `project-plan`, `verify` and `measure` in the Weft source index.

The root library preserves public imports. weft-shell owns terminal handoff and optional inference. Start with a single matching source topic. For example, run python3 scripts/context.py handoff from the Weft repository.

Start with `weft/docs/decisions/0020-local-diagnostics.md` for focused measurements, missing-file diagnosis, task evidence and the boundary with general inspection. For per-role inference checks and fixed, opt-in file writes, see `weft/docs/debugging.md`. Run python3 scripts/auto-session-test.py from the Weft checkout after building.

**Preserve this.** A human owns each interactive submission. Preserve ordinary Bash-style operation with the AI feature disabled. The shell alone owns execution, session state, foreground jobs and host observations.

From the parent directory, open `weft/AGENTS.md`, then `weft/shell/src/editor/submission.rs` and `weft/scripts/pty-test.py`. Check with `(cd weft && ./scripts/check)`.

**Open work.** Check the physical desktop with real scaling and resize. Exercise remote hosts, signal-ignoring jobs and terminal-specific graphics limits before distribution.

See `weft/docs/decisions/0022-diagnostic-notes.md` for current routing. `/inspect measure` is local in both builds. `weft/scripts/shell-independence.py` checks rc, persistent state, local inspection, command status and history without inference.

Read `weft/docs/decisions/0023-numbered-notes.md` and `weft/scripts/session_evidence.py` for the three independent diagnostic grades. Shared picker titles are supplied explicitly in `weft/shell/src/editor/picker.rs` and `weft/shell/src/editor/workbench.rs`.

For transient tools read [the screen decision](../../weft/docs/decisions/0024-background.md). The native-panels, pane and inline topics cover direct Kwi graphics, a validated tmux snapshot and the portable DEC 1049 fallback. Run the [screen checks](../../weft/docs/testing.md#transient-displays). For direct HUP and TERM read [foreground shutdown](../../weft/docs/decisions/0025-foreground-shutdown.md) and run `python3 scripts/ownership-test.py` after building.
