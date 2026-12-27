# How the projects fit together

Follow dependency direction from the application to the smaller libraries it uses.

| Consumer | Direct local dependencies |
| --- | --- |
| Weft shell | Weft facade, editor, UI, terminal and optional agent and provider |
| Weft facade | Context, editor and Praxis |
| Agent | Context with guides and provider |
| Provider | Context for packet types and cleaning |
| Context | Search and Praxis |
| Editor | Search |
| UI | Theme and search |
| Showcase | CLI, editor, terminal, theme and UI. Synthetic examples only. |
| Process | CLI and search, plus UI, theme and terminal for the default `tui` feature |
| CLI, Praxis, search, terminal and theme | No local dependencies |
| Synweft | Collaboration, editor, Git and GUI |
| Spool | Git, search, terminal, theme and UI |
| GUI | Theme |
| Desktop shell | GUI, search, collaboration and context |
| Compositor | No local dependencies |
| Collaboration and Git | No local dependencies |

Each directory owns a separate Cargo workspace. Run `./scripts/guide --deps weft` for checkout order. Cargo still resolves optional manifests during a standalone build. Inspect `weft/scripts/architecture.py` for the production feature check.

The overview is a development tool. Nothing links to it. Sibling files can change underneath a lockfile. Compare `./scripts/guide --revisions` before reproducing a result. Release coordination is separate from product versioning.
