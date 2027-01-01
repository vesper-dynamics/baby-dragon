# Reference collection and design review

**References are evidence and inspiration, not templates to clone.** Baby Dragon has its own design and architecture. Use external examples to identify interactions that work, then adapt the behavior to our actual workflows. Do not wholesale copy another shell, proprietary visual assets or a repository's implementation. Review licenses and attribution when reusing any actual code/assets.

## Design references

| Reference | What to study for Baby Dragon |
| --- | --- |
| [Zed](https://zed.dev/) | Content-led editing, clean chrome, focused work, navigation that doesn't dominate the document |
| [ChatGPT](https://chatgpt.com/) | Conversational surface, bottom composer, messages/results above, activity/thread context and explicit controls |
| [Visual Studio Code](https://code.visualstudio.com/) | Discoverable commands, keyboard navigation, context-sensitive actions; avoid adopting the permanent dense IDE layout |
| [Smooth](https://github.com/fursonek/smooth) | Unified shell interactions and interactive compact activity representations; inspiration only, GPL-3.0 repository, do not copy implementation |
| [Hull](https://github.com/vyeos/hull) | Separate top-left spaces, central information, top-right system controls, dynamic dock, motion and placement behavior; MIT repo, study with proper licensing and attribution |
| [Reel](https://github.com/vyeos/reel) and related vyeos tools | Content-first media, minimal controls that appear when needed, practical clean native app behavior; review each project's own license |
| [Material Design](https://m3.material.io/) and [Material Symbols](https://developers.google.com/fonts/docs/material_symbols) | Familiar controls, semantic colors and states, accessible hierarchy; original appearance and coherent solid-first design |
| Scott Jenson's attention-oriented ideas | Quiet peripheral availability and intentional focus composition, not forced tiling or over-automation |
| Apple interfaces | Fluid continuity, purposeful animated feedback, quiet at rest; aim for quality and behavior, not copying Apple's appearance/branding |


## Design review

The [surfaces and islands](surfaces-and-islands.md), [interaction](interaction.md), [visual language](visual-language.md) and [motion](motion.md) describe Baby Dragon’s own experience. Review the real activity, the prominence of its content, the usefulness and placement of its controls, continuity through transitions and consistency with other applications. The [interface verification guide](../operations/style.md#interface-verification) covers testing the resulting implementation.
