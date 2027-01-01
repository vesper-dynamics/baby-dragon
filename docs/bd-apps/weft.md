# weft — independent shell and terminal workspace

Weft is a Bash-style Linux shell built on Baby Dragon’s terminal foundations. Brush runs commands, jobs, startup files, and scripts in one persistent shell. Weft owns the prompt and terminal between foreground programs. It keeps the command draft editable while the user accesses history, help, completion, or the F2 workspace.

## Role and design direction

Weft stays a complete interactive shell, not a mandatory assistant runtime. Brush is the current persistent command engine; Bash/Zsh compatibility remains useful, and any later engine adapter must preserve real job control, startup state, cwd and foreground program handoffs. Keep ordinary commands fast and deterministic, with natural-language assistance explicitly invoked when wanted. The user owns submission; assistant suggestions are editable drafts, not commands silently executed.

The [Command-line interface contract](../bd-terminal/command-line-interface.md) lets independently installed tools expose typed capabilities, help/completion, structured results and predictable errors. Weft can discover and invoke those through authorized adapters without reimplementing the tools, requiring the optional dragon router or treating ANSI output as a command schema. Keep ordinary shell syntax compatible and offline use first-class.

The shared collaboration and context model applies to the terminal as follows:
- A running task maintains a goal, constraints, attempt/verification evidence and bounded context through [Praxis and bd-intelligence](../bd-intelligence/overview.md). Ordinary commands remain independent of task tracking.
- For integrated assistance, retrieve only relevant evidence and preserve freshness, provenance, conflicts and omissions. Model identity, actor attribution and authorization are distinct. Provider/model choice, redaction and scope remain inspectable, not permanent UI clutter.
- Reuse bd-editor for editable proposals, anchors/revisions and selection; review and submission are separate. Actual domain tools enforce their own permissions. Never execute generated shell text behind the person's back, or claim success just because a process exited.
- Human or deterministic scripts can complete the whole workflow without inference. A shared activity can link to bd-chat and other native apps through [local integration](../bd-intelligence/local-ai-integration.md); Weft remains the terminal shell, not an all-purpose chat IDE.

## Editing and assistance

- F2 parks the whole draft and opens the workspace. Cancelling returns the draft, cursor, and selection. Enter in an open completion list chooses a result; submit separately when the line is ready.
- An assistant can propose a change for review in the editor. Draft edits, paste and model output stay in the editor until the person submits the command.
- `bd-editor` owns draft state and proposals. [Praxis](../bd-intelligence/praxis.md) tracks the task, attempts, and what still needs proof. `bd-context` selects relevant evidence within a budget. `bd-provider` handles model connections and `bd-agent` handles integrated assistance.
- With assistance enabled, `/model NAME` chooses a model and `/configure` opens settings. `--clean` skips default profiles and startup files.

The [terminal framework](../bd-terminal/overview.md) supplies shared views and terminal presentation. Build and operation are documented in the source repository.

Source in `weft/README.md`, `weft/HANDOFF.md`, and `weft/docs/interfaces.md`.
