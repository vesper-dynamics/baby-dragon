# Skills

Skills provide reusable working practices for people and AI building software
together. They turn shared design direction into focused, task-specific
guidance: how to work with the frameworks, write software, present an interface,
and maintain documentation.

A skills collection lives in Git as independent Agent Skills packages. Each
package contains a brief description, focused instructions and supporting
material. Agents discover the relevant skills from their descriptions and
retrieve their content when needed, keeping the rest outside the working
context. Task skills compose focused foundation skills, and discovery
distinguishes the two categories.

bd-skills serves the local collection through MCP and provides a native
terminal browser. All clients use the same source rather than maintaining
separate copies of the guidance. Discovery returns compact names, descriptions
and categories; retrieval returns the selected skill content. Related skills can
be retrieved together as the current task needs them.

The [project guide](../../scripts/guide) complements the catalogue: exact owner
routes identify the relevant documents and source; ranked subject search and
dependency/consumer lookup scope larger work. Neither tool loads the entire
project into an agent’s context.

Development foundations describe shared engineering, Rust implementation, API
design, components, experience,
repository organization, documentation, verification and data integrity. Task
skills compose the appropriate foundations for design, building, redesign,
modification, shared component construction and modification, suite changes and
investigation. The skills
provide common direction while leaving task-specific decisions with the
participants.

The collection is maintained in the independent `bd-skills` repository. See
[contributing](../../CONTRIBUTING.md) for the development entry point and
`bd-skills/README.md` for the local server and terminal browser.
