# Shared rules

These apply in every Baby Dragon repository. Each repository's own AGENTS.md
adds only its purpose, where to start and the limits that are special to it.

## Start

1. Find the owner with `./scripts/guide --find TERM`, or start in [design](docs/design.md).
2. Read that repository's AGENTS.md and HANDOFF.md, then the test for the behavior.
3. Run `git status` and `git log -5` in every repository you will touch.

## Several AIs work here

- One AI per repository at a time. Uncommitted work you did not make means it
  is taken: leave it alone, and ask the user if it blocks you.
- Repositories stay separate. No merging them and no rewrites.
- Shared code has one home. Use the shared crate or extend it; never copy it.
  Looks belong in bd-gui and bd-theme.

## The desktop is in use while you work

- Change live programs only with `~/bd-dev update NAME`. It builds committed
  code, runs the checks and switches a whole set. `~/bd-dev restore` goes back.
  See [live updates](docs/operations/development-overlay.md).
- A compositor change needs a new session. Say so; never end the user's session.
- Leave `/usr`, pacman, login settings and running programs alone. Stop only
  what you started.

## Change

- One behavior at a time. Start from a failing check and keep the diff small.
- Small files with one purpose, each opened by a `//!` ownership header.
  Document public items and explain constraints, not syntax. See
  [style](docs/operations/style.md), and [UX direction](docs/bd-ux/overview.md) for
  anything visible.
- When a shared contract changes, test a real consumer too.

## Ask the desktop

- `bdctl --as NAME status` says what is live and how the last session ended;
  `log`, `health` and `layout` say more. Use your own name, such as `gpt`. If it
  refuses, ask the user for access; never use another name or change it yourself.

## Test

- Run `./scripts/check` in the repository. Never weaken a check, lint or
  `forbid(unsafe_code)` to pass it.
- Test data is synthetic. Never read or store credentials, personal files,
  command histories or logs.
- Graphical tests run through [bd-testkit](../bd-testkit/README.md), never on
  the user's screen and never with their own copy of a private session.
  No test touches real services, devices, accounts or settings.

## Finish

- Commit finished work locally in the repository that owns it. Review the
  staged diff and add `Agent:` and `Requested-by:` trailers.
- Push, publish or package only when explicitly requested.
- Record the new commits in [revisions.toml](revisions.toml), then run
  `./scripts/guide --revisions`.
- Rewrite HANDOFF.md; do not append to it. One page with three headings: **True
  now**, **Broken or untested**, **Next**. History is in `git log -p HANDOFF.md`.

`./scripts/check` here enforces the page limits, the link to these rules and
that no rule is copied between repositories.
