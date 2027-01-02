# bd-terminal — shared terminal framework

The terminal framework has four crates: `bd-terminal`, `bd-ui`, `bd-theme`, and `bd-cli`. `bd-process`, `bd-skills`, `bd-showcase` and Spool share its event loop, `bd_terminal::runner`. [Weft](../bd-apps/weft.md) uses the same pieces with its own asynchronous prompt loop.

| Crate | What it owns |
|---|---|
| `bd-terminal` | The terminal lease, raw input, decoded events, resize, the event loop, signals, alternate screen, native graphics placement, and restoration |
| `bd-ui` | Ratatui cells, layouts, text views, controls, searchable lists, tables, charts, and reusable surfaces |
| `bd-theme` | Semantic roles, named themes, palette depth, and monochrome cues |
| `bd-cli` | Command grammar, option validation, completions, help, and structured discovery and output |

`bd-search` supports the framework’s lists and filters through bounded, cancellable, stable ranking, quoted phrases/regex, exclusions, weighted fields and UTF-8 highlights. The same search library serves the launcher, document search and app lists.

Shared semantic themes include a monochrome terminal fallback; both graphical and terminal applications inherit the shared saved appearance through `bd-theme` (falling back to `Dragon`), while preserving explicit overrides and `NO_COLOR`. The renderer-neutral command registry, virtual row and draft models can be reused by native bd-gui without Ratatui or terminal I/O.

## Related design and contracts

- [Command-line interface](command-line-interface.md): common independent command grammar and discovery.
- [Weft](../bd-apps/weft.md): independent shell and terminal collaboration client, not a framework dependency.
- [bd-gui](../bd-gui/overview.md): native visual framework; share renderer-neutral models where practical, not Ratatui/terminal I/O.
- [Shared UX](../bd-ux/overview.md): user-visible interaction principles; keep terminal input/presentation semantics consistent without copying native widget code.
- [Architecture](../architecture.md): independent crate ownership, native capability boundary and local integration.

## Build a terminal app

Draw with `bd-ui` in memory and run the application with `bd_terminal::runner`, which handles redraws, signals, suspension and handoff. The application chooses what a typed action does. Keep input ownership in a single terminal lease and release it when handing the terminal to another foreground program. Paste is one edit. Renders can reuse unchanged rows.

Weft has a native placement for direct Kwi, a retained viewport path for a verified tmux pane, and text or alternate-screen paths for other connections. The terminal crate owns placement and cleanup, the UI crate can build the surface, and Weft decides presentation for the current session.

## Try the gallery

From the `bd-showcase` checkout:

```sh
cargo run --release --locked
cargo run --release --locked -- run --page Spinners
```

The gallery exercises a split editor, a multi-rate monitor, widget controls, and activity indicators. ASCII, monochrome, and reduced-motion choices share the same views. The separate archive consumer builds the packaged libraries together, without a shell runtime.
