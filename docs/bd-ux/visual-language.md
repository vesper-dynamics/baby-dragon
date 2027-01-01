# Visual language

**Active direction.** Baby Dragon looks like one product even when its apps and surfaces are independently developed. [Overview](overview.md) defines the experience; [bd-gui](../bd-gui/overview.md) and bd-theme implement reusable components and tokens. Component dimensions and palette values come from the shared foundations, not arbitrary per-app numbers.

## Hierarchy

A primary content sheet owns the window. The interface frames the work lightly rather than dividing everything into boxes. Use a small number of meaningful surface roles: background, content, raised/contextual surface, selected/active, and overlay. Use separators, whitespace and alignment before adding outlines, cards and containers. Reserve elevation for controls or surfaces actually above the work. Avoid multiple stacked borders, wasted padding, needless badges and decorative panels.

Material Design is the initial shared visual foundation for familiar controls, semantic roles, component states and hierarchy. Begin with solid, readable surfaces; translucent/glass treatment is an optional coherent appearance layer, never a requirement or isolated effect. Test contrast and focus over actual wallpapers, with a solid fallback. Follow [WCAG contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html); meaning never depends on color alone.

The default Dragon appearance is black with a readable blood-red accent and the supplied sleeping-dragon wallpaper. Other palettes and explicit user choices are supported; the layout and component roles do not change with theme. Text, status, focus, disabled states and contrast must remain legible in dark/light themes. Accent means emphasis/selection, not every border or label. Use color, shape and text/icon cues together for important state.

## Shared tokens and components

| Token family | Contract |
| --- | --- |
| Color | Semantic surface, text, accent, focus, success/warning/error, disabled, selection and border roles. No hard-coded app palette. |
| Typography | Shared readable family/scale for body, labels, headers and metadata. Content hierarchy first; no tiny developer-oriented labels. |
| Spacing/density | Consistent logical units and comfortable/compact preference where appropriate; do not squash hit targets to create a minimal look. |
| Shape/elevation | Restrained radii, elevation and shadows for real hierarchy; glass/blur optional and globally consistent, not bolted on app by app. |
| Icons | One shared rounded Material Symbols family for standard controls; distinct app branding where useful. Preserve license notices. |
| Motion | Shared enter, morph, selection and leave behavior from [motion](motion.md), not independent animation constants. |

Use recognizable symbols: gear = settings, hamburger = more/menu, magnifier = search, close/minimize/maximize in the agreed window order. Icons need accessible names and tooltips; add text where a symbol alone would be ambiguous. Familiarity outweighs creating a novel new icon for every action.

## Consistency rules

- Window chrome is the same reusable component and preserves a real drag region. Place controls near what they affect and in the same origin edge across apps; exceptions need a reason.
- Contextual controls and islands share shape, focus, contrast, spacing and motion. A mini isn't a miniature screenshot of a giant settings window.
- Hover is transient tonal emphasis; selection/active is persistent and clearly marked; keyboard focus is an explicit, unmistakable outline even over an active selection. These states can coexist. Use the same states for pressed, disabled, pending and error across surfaces. A status indicator reflects actual state; it is never decorative proof of a feature.
- Test 4K and ordinary sizes, fractional scaling, high contrast and reduced motion. Assets and geometry must be crisp, labels adapt, control targets remain usable. No single screenshot or personal display setting establishes universal layout.

Describe hierarchy, visual relationships and shared behavior here, not exact pixel dimensions. Consolidate existing bd-theme/bd-gui primitives and adjust them centrally through real screenshots, recordings and ordinary use rather than invent different local values in every app.
