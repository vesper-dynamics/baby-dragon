# Terminal · bd-terminal

Own and restore a Unix terminal during an interactive prompt.

Lease::acquire saves stdin modes, enters raw input and enables requested protocols. Drop attempts to restore state. byte reads exactly one byte. ready polls without buffering. Weft owns escape decoding, signals, foreground jobs and resize policy. Forced termination cannot run a destructor.

**Preserve this.** Only one lease may exist in a process. Release it before launching another terminal owner. Only emit trusted control strings. A caller must check for a TTY and handle shutdown.

From the parent directory, open `bd-terminal/AGENTS.md`, then `bd-terminal/src/lib.rs` and `bd-terminal/src/overlay.rs`. Check with `(cd bd-terminal && ./scripts/check)`.

**Open work.** Check compositor timing, real display scaling, disabled graphics and remote multiplexers before distribution.

Use `bd-terminal/src/screen.rs` for full-screen applications. `bd-terminal/src/input.rs` keeps bracketed paste separate from shortcuts. The optional Linux signal guard has a single-thread contract. See [application ownership](applications.md).

`bd-terminal/src/runtime.rs` is the event boundary. Virtual supplies a scripted clock and stores validated frames. `bd-terminal/src/options.rs` controls protocol requests, capability hints and explicit OSC builders. `bd-terminal/src/events.rs` decodes focus, mouse and modified keys. Check both application PTY tests.

Screen::present_rows accepts borrowed SGR rows, invalidates on failed write and emits nothing for unchanged frames. Test the diff in `bd-terminal/src/screen.rs`.

For an already leased shell use bd-terminal/src/overlay.rs. One revocable handle serves nested pages. The optional `bd-terminal/src/graphics.rs` places a single image above native text and owns its deletion. Reproduce primary restoration with the [Weft libvterm and libghostty-vt checks](../../weft/docs/testing.md#transient-displays). For foreground child shutdown see `weft/shell/src/terminal/shutdown.rs`.

The decoded key's `shortcut_parts` supplies a canonical key name and modifiers
for the shared command registry. Paste, focus, rejected sequences and pointer
events never produce shortcut intents. Legacy terminals cannot distinguish all modifier combinations.
Unsolicited OSC/DCS/SOS/PM/APC payloads drain in constant space until their
terminator and never become commands.
