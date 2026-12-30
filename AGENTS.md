# Where to resume

The parent directory contains independent repositories. This one owns the map, development conventions and integration record. No application links to it.

1. Run `./scripts/guide --find TERM` or open one file in [topics](topics). Read the matching project's AGENTS.md and HANDOFF.md, then the test named by that topic. Start with one failing behavior.
2. Check branch, working tree and recent history **in each repository you will touch**. Preserve local changes. Consult `./scripts/guide --deps NAME` when changing dependencies. API changes need a test at the consumer too.
3. Match the project's [coding standard](docs/style.md) and [shared UX direction](docs/ux-design-direction.md) for visible changes. Review anchored controls, reliable window drag, keyboard focus, content-first presentation and actual rendering. Keep tests synthetic. Do not read credentials, real command histories, traces or broad machine inventories for orientation.
4. Run the project's checks. Update the relevant topic when ownership moves. Run `./scripts/check` here for the map and `./scripts/check --all` for all projects. Record failures with exact scope and reproduction steps.
5. Commit each coherent change in its owning repository with `Agent:` and `Requested-by:` trailers. Review the staged diff. After integration, record exact sibling revisions in revisions.toml and verify with `./scripts/guide --revisions`. Never publish without authorization.

## Context limits

Give each topic one purpose, an owner, a concrete invariant and a focused check. Keep it under 4 KiB. Link to code for detail. Split long topics at a behavioral boundary. Use Weft's narrower source index for cross-repository shell work. Current implementation and tests take precedence over old design proposals.
