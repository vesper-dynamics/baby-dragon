# bd-viewer — image and PDF viewer

Viewer is a native, read-only viewer for local images, animated GIFs and PDF documents. The image or page occupies the full work surface; controls appear when interacting and recede when idle.

## Surface and controls

Contextual controls surround the picture without resizing or shifting it, following the [shared UX](../bd-ux/overview.md).

- The receding unified header holds the leading inline menu (`File` and `View`), current document identity with folder or page position, and trailing window controls.
- A floating bottom control island groups sibling file stepping, multi-page PDF navigation, zoom and fit/actual-size toggle, lossless display rotation and details when relevant.
- Path entry (`Ctrl+L`), document details and EXIF (`I`) and transient status messages appear as floating overlays that dismiss with Escape or an outside click and restore focus to the canvas.

## Interaction

Arrow keys step through sibling files in the folder; `PageUp` and `PageDown` change PDF pages. Scroll wheel and `+`/`-` zoom continuously, drag pans when zoomed, `F` fits to window, `1` shows actual size and double-clicking the picture toggles between fit and actual size. `R` and `Shift+R` rotate the display losslessly in memory without modifying source files.

## Foundations

Native Wayland presentation uses the shared graphical and theme foundations (`bd-gui` and `bd-theme`, defaulting to Dragon). PDF rendering uses Poppler. Source files are never modified, symbolic-link targets are refused, and `--capture` saves explicit screenshots to new PNG files only. Ordinary viewing operates without inference.
