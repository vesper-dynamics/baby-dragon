# Working on Baby Dragon

Each repository describes its own purpose, entry points and local constraints.
Shared working practices live in [bd-skills](../bd-skills/README.md).

## Start with the relevant skills

1. Use the requested task skill or discover one with `list_skills(kind: "task")`
   through bd-skills. Read it with `read_skill(name: "...")` and retrieve only
   the foundations needed for each stage, batching reads with `names`. Use
   relevant foundations directly if no task skill fits.
2. If MCP is unavailable, use the local collection at `../bd-skills/skills/`.
   Each named directory contains its `SKILL.md`. Read `bd-development-workflow`
   and the relevant task or foundations, not the entire collection.
3. Use `./scripts/guide NAME` to locate a known owner, or `--find TERM` for
   an unknown subject. Follow the returned source and design routes. For a
   shared change, `--consumers NAME` locates affected repositories.

The skills describe the current development direction. Existing code and older
patterns are context, not a reason to expand the agreed task.

## Working checkout and live desktop

- [Live updates](docs/operations/development-overlay.md) through `~/bd-dev`
  build committed code and switch restorable sets. Only update a running
  program when requested. A compositor change needs a new session; leave the
  user's session, installed packages, login settings and running programs alone.
  Stop only processes you started.
- `bdctl --as NAME status`, `log`, `health` and `layout` expose session diagnostics.
  Use your assigned client identity and request access if denied.
- Tests use synthetic data, isolated sessions and existing test infrastructure;
  they do not use personal files, live services, devices, accounts or settings.
- Push, publish, package or install only when explicitly requested.
