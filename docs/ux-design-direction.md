# Baby Dragon – UX design direction

**Status:** Living design document, started 2026-12-30. Guides the shared desktop shell and application suite across `bd-theme`, `bd-gui`, `bd-desktop`, `bd-compositor`, and Baby Dragon applications.

## Purpose

> The computer should feel like a place where you do things, not a machine you have to operate. The interface stays out of the way, while everything you need remains within reach.

Build an approachable, attractive, flexible desktop and application suite for ordinary users, not an interface made for developers. Baby Dragon should feel familiar enough to use immediately while improving how the desktop behaves. The Vesper themes remain available as personal identities, not the basis of the default product appearance.

The design principles apply to the desktop shell and all Baby Dragon applications. Implement them through the shared interface foundations rather than making each application invent its own interaction patterns. Appearance, layout, and behavior should be independently configurable.

## 1. Shared design principles

- **Content first:** the interface supports the task; it does not compete with it. Keep chrome compact; reduce unnecessary boxes, headings, labels, and controls.
- **Familiarity:** use conventions people have learned over years. A click opens an app. A gear opens Settings. A hamburger opens More. A magnifying glass means Search. Avoid inventing new metaphors for familiar actions.
- **Icon-first:** use recognizable symbols instead of words where meaning is obvious. Use a label or tooltip where an icon alone is ambiguous, and provide accessible names for controls. Keep the icon family consistent.
- **Icon source:** Google's [Material Symbols](https://developers.google.com/fonts/docs/material_symbols) are licensed under Apache 2.0; the Rounded variant is the shared family for interface controls. Preserve the required license notices. Application icons and branding need not be monochrome control symbols.
- **Modular surfaces:** independent regions can grow, shrink, move, or disappear as needed. Don't fill empty space merely to form a rectangle.
- **Appearance:** softly rounded forms and calm, legible surfaces. Glass, blur, color and motion should enhance the experience rather than make essential information dependent on effects.
- **Color:** use shared semantic roles for backgrounds, surfaces, foregrounds, accents, emphasis, and success/warning/error states. Light and dark modes should both be well considered. Test actual rendered interfaces, including focus, hover and selection together. Use WCAG contrast guidance as an accessibility benchmark: 4.5:1 for ordinary text, 3:1 for essential non-text controls/state indicators; don't convey meaning through color alone.
- **Immediate, reversible actions:** routine actions need no repetitive confirmation. Launching an app is intentional; it can be closed. Prefer feedback and undo. Reserve warnings and confirmations for consequential, risky, or destructive operations.
- **Settings:** keep customization in a coherent Settings interface, not scattered through the shell as permanent controls. Quick Settings is for frequently used, immediate system controls. All shell entry points reopen or focus the same Settings window, including repeated clicks during launch.
- **Design with real use:** observe the whole interaction, agree on the design, then implement. Test by living in the desktop, not just admiring screenshots.

## 2. The Bar and its Islands

The bar is a modular shell surface rather than one fixed strip. Each island is responsible for one distinct function or tightly related group.

### Layout and customization

- **Preferred split composition (agreed 2026-12-30):** four distinct areas, not a permanent full-width panel. Upper left: Spaces, including ordinary workspaces and eventually isolated and disposable spaces. Upper centre: date/time, calendar and notification information. Upper right: system controls and Settings only. Bottom centre: pinned and running applications in a compact dock; separate interactive minis (e.g. Now Playing) appear beside it only while relevant. A traditional single panel, dock or islands layout remains available.
- The information island rests as date/time. Hover reveals a notification bell (keyboard/touch access must remain available); a new notification briefly expands it, then it returns to the clock. History remains accessible beneath the same island. Do Not Disturb is a system setting, not a second notification surface.
- Spaces are not all virtual desktops: existing workspaces can switch directly; future compartment controls must distinguish persistent and disposable isolated spaces and their actual lifetimes. Do not claim isolation from visual grouping alone.
- Islands size to their contents instead of reserving unused space. A user can add, remove, reorder and move them between positions. A continuous glass strip is an optional layout, not a different interaction model.
- App icons can be dragged into a preferred order; grouping keeps running instances manageable. Pinned and running apps are immediately recognizable.
- Treat the bar as useful with three islands or fifteen. Examples of optional islands: date/weather, CPU, memory, GPU, disks, network, battery/device status, AI usage limits, GitHub activity, screen time, and wallpaper controls. AI functions are not a required default.
- Support each display independently, including top, bottom, and vertical side placements. Users choose which islands are shown on each display.
- Visibility modes: always visible, auto-hide, or hide when a window overlaps/reaches the bar. Revealing it should feel immediate and directional: the edge activates the bar around the pointer and it opens outward. A configurable attention request may also reveal a hidden bar.
- Settings controls placement, ordering, size, enabled islands, and visibility. Workspaces needn't appear unless the user enables/creates them.

### Running applications

- Hover reveals a live preview of windows; grouped apps offer selection of their windows. A preview can be dragged to the target position or display to move its window. Clicking activates the intended window.
- Where the app exposes a compatible media session, its preview may include playback controls. They should remain optional and must not control an unrelated player.
- Apps requesting attention get a clear, restrained indication (amber is a candidate). Make the status distinguishable without relying on color alone. It should not become a distracting permanent animation.
- Pinned applications remain in stable positions as windows open and close.

## 3. Motion and interaction feedback

Motion should connect cause and effect. All Baby Dragon apps should share a consistent set of interaction states, timings, and transitions.

- Icons can gently enlarge near the pointer; tactile pressed states give clear feedback.
- Opening an app gives a brief launch indication until the window arrives. Avoid endless or distracting bounce effects.
- A menu or popover grows from the control that caused it and closes back naturally. A button can respond from the point of contact; island elevation can follow hover.
- Motion must not obscure content, shift the target unexpectedly, or delay normal actions. A stable target/anchor stays put while a related island changes size. When the destination changes mid-motion, retarget from the currently drawn value and carry bounded velocity rather than restarting.
- Coordinate geometry, opacity and hit regions from one continuous motion sample. Reveal just the space available at that frame, retain departing content until its space closes, and preserve the size of surrounding content when possible. The information island bell is the first reference for this pattern.
- Evaluate smoothness separately from visual timing: verify interruption, short and long transitions, frame pacing at actual display refresh, and responsiveness while the machine is busy. Screenshots alone cannot establish smooth motion.
- Starting timing tokens: controls 140 ms, enter 200 ms, leave 130 ms, morph 280 ms. These are a shared starting point, not mandatory durations for every interaction. Render at the display's frame cadence only as long as a surface is moving; don't run a permanent animation loop. Keyboard activation and typing never wait for decorative motion.
- The original shared scalar motion foundation lives in `bd-gui::motion`; the first Split presentation uses it for the changing information width and media mini. Menus use the shared entry token. Further dock reordering, animated exit, window transforms, and physical-device visual polish are follow-up work.
- Provide a calm styling option with no bounces and adjustable motion speed/intensity. Reduced or disabled animation must retain clear state feedback and the same behavior.

## 4. Contextual activity and temporary workspace

Contextual activity does not need one overloaded home panel. In the Split composition, the upper information island owns calendar and notices; the bottom can have separate interactive minis for ongoing playback, tasks, timers, transfers or other live activity. Clicking expands the related surface from its origin. The main app dock does not move just because a mini appears. Additional attention and collaboration modules come after this basic shell is dependable.

- Show relevant media playback (optionally a waveform), timer/focus countdown, next event, notification, volume change, microphone/camera use, or a temporary code when applicable. Active microphone/camera state must be clear and accurate.
- The expanded surface can offer media seeking, player volume and optional lyrics when supplied; timer, stopwatch and focus controls; notifications, calendar, tasks and a temporary stash.
- Calendar shortcuts may accept plain-language events, show reminders and join a meeting when a valid meeting link is present. Support locale-appropriate date formats and optional additional calendars, including Persian, Islamic, Hebrew and regional lunisolar calendars, as a future capability.
- These are candidate modules rather than obligations to build everything at once. Let users choose what belongs on the bar and what belongs in another surface.

### Clipboard and stash

- A keyboard shortcut (e.g. Super/Win+V) opens searchable clipboard history. Show text, links, colors, file references and visible image thumbnails. Typing searches; arrows navigate; Enter inserts the selection into the focused destination.
- Permit frequently used items to be pinned. Retention duration, history size and whether history is enabled belong to the user. Sensitive content should be handled carefully; provide clear history controls.
- A temporary stash can receive dropped files or clipboard items and let people drag them directly into other apps.
- Optional conveniences: text extraction from an image and a QR code for sharing a link with a phone.

### Capture and temporary items

- A new screenshot can appear briefly at the activity island, with a clear path to inspect, annotate, save or drag it to another application or folder.
- If ignored, the temporary preview disappears while the actual capture remains accessible according to the user's capture/history settings.
- Optional finished-download notifications can offer the same immediate open, reveal, or drag-and-drop behavior.
- The transient surface should be dismissible, unobtrusive, and not block unrelated activity.

## 5. Apps, Start, Search and Command Palette

Apps and commands should be easy to discover without filling the screen with everything installed. The launcher, search and command palette are one shared surface with two entry modes, not overlapping tools. They share search results, ranking, actions and interaction rules. The palette is on demand and disappears completely when dismissed; it does not reserve permanent bar space.

- **Super/Windows or Apps icon:** opens Apps mode, anchored to the Apps island, with pinned favorites and app discovery visible. Typing immediately enters the same search experience.
- **Super+Space or search icon:** opens the same surface directly in search/command mode with the input focused; the centered presentation is the proposed keyboard default, while a clicked search icon anchors its panel to the source. Escape dismisses it, and an ordinary activation closes it.
- Both entry shortcuts are remappable. Keyboard-layout switching is a separate action; detect or expose conflicting bindings rather than silently overriding one. The shared pattern also supports context-specific commands within individual applications without duplicating interface design.
- Pin the handful of frequently used apps to the dock. Use a compact phone-like all-app grid to browse everything else. Search and browse are modes of one palette, not two permanent launchers.
- **Input at the bottom:** keep the typing field at a stable lower edge, with results appearing above it. The panel sizes to the visible results, scrolls within a bound, and closes on Escape or normal activation. Keyboard invocation is centred; click invocation is attached to the Apps control.
- Show pinned favorites first where meaningful, with drag reordering and optional grouping into folders. All apps remain discoverable as a compact list or grid; users can choose the view.
- Start typing to find apps, games (including installed Steam games where available), settings, system tools and local files. Search tolerates ordinary typos and, where practical, keyboard-layout mismatches. Ranking can learn from the user's repeated selections for the same query.
- Support calculations and date arithmetic, plus concise action shortcuts (for example timers, searches, or opening a known service). Show the action clearly before executing it. Ordinary launch or activation requires one deliberate selection, no second confirmation.
- Web search uses the user's chosen engine or configured provider. Local file search and web results should remain clearly distinguishable.
- A context menu exposes relevant actions: pin/unpin, reveal the program location, app details, uninstall, or launch with elevated permissions where explicitly supported and appropriate. Uninstall and privilege escalation use their actual deliberate system safeguards.
- Search, keyboard focus, hover, selected state, and active state must be clearly distinguishable. A soft surface tint alone is not enough when it is the only indication of what pressing Enter will activate.

## 6. Window switching

- Alt+Tab presents live windows with recognizable app association. Make it quick to identify the correct window.
- Allow keyboard filtering and direct selection of a numbered entry; support mouse/touch selection too.
- Provide deliberate close shortcuts (Delete or Ctrl+W are candidates), with normal application handling for unsaved work.
- Keep the switcher consistent with the visual language and behavior of bar previews. Multi-monitor window handling should feel predictable.

## 7. Mouse, keyboard and touch

Use an established interaction vocabulary across the shell and apps, not special rules for every surface.

- Primary click or tap activates; hover previews or reveals secondary information; right-click or long-press opens context; dragging rearranges or moves an item. Scrolling should act on the indicated list or control and not unexpectedly change unrelated state.
- Preserve familiar system shortcuts and keyboard navigation: Super for Apps, Alt+Tab to switch windows, Super+D for desktop, Super+V for clipboard, Escape for dismissal, arrows to navigate and Enter to activate. Additional shortcuts are candidates to evaluate against existing Linux conventions and conflicts.
- The same action should work consistently wherever it appears. Don't require a second click to confirm something already obvious and reversible.
- A tap activates the same ordinary action as a click. Long-press opens the contextual menu; don't make normal actions depend solely on hover.
- Lists can use natural touch scrolling with momentum. Drag targets should have comfortable hit areas.
- When a touch user focuses a text field, offer the on-screen keyboard as appropriate. The bar and popovers should adapt to the keyboard and remain usable.
- Preserve keyboard navigation, focus indicators, pointer input, and accessibility. The interface cannot rely exclusively on a mouse, touch, hover, or motion.

## 8. Quick Settings and system status

Quick Settings is a compact, configurable surface for frequent, immediate system actions. It is not a substitute for the full Settings app, a media player, a tray of application shortcuts, or a notification center. System controls live at the upper-right island; media controls live in independent minis, notices and calendar in the upper-centre information island, and background-app icons optionally beside the app dock. DND remains a system control. Show only real supported operations; unavailable devices and controls must never look enabled.

- Core controls can include Wi-Fi, Bluetooth, audio output, volume, per-application sound, brightness (including supported external monitors), power mode and night light. Bluetooth accessories can show battery status when available.
- Other optional tiles: dark mode, airplane mode, hotspot, VPN, battery saver, microphone mute, color picker, and display arrangement/mirroring (including a shortcut like Super+P).
- Tiles can be added, removed and reordered in Settings. Show state clearly and keep terminology and icons familiar; a toggle acts immediately and reflects its real current state.
- Connected removable storage (USB, cards, external disks) has a temporary entry to open or safely eject. It disappears when the device is removed.
- Show a keyboard-language indicator only when multiple keyboard layouts exist. Clicking opens the options; mouse-wheel cycling is a candidate shortcut if it proves comfortable.
- Clock options can include seconds and alternative date formats; Bluetooth battery status can be shown as compact rings. Indicators not needed by a user can be hidden in Settings.
- System status surfaces should show useful information without announcing everything all the time.

## 9. Shell personalization and interoperability

The shell should be adaptable without forcing people to rebuild their desktop or relearn routine actions.

### Panels and displays

**Spatial continuity:** any window, panel, menu, or preview connected to a bar icon or island opens beside its actual source, above, below, or inward from the bar according to its position and available screen space. Keep that relationship visually apparent during opening, use, and closing; do not make a related surface appear at an arbitrary place on the screen.

- Let users choose between attached panels that expand from their islands and floating panels that open beside the bar without rearranging the bar. Position them toward the available screen space (above a bottom bar, below a top bar, inward from a side).
- Preserve the position of other controls when opening a floating panel so targets don't move unexpectedly.
- Allow a bar on the primary display only or on selected displays, with independent placement, visibility and enabled islands for each. Per-display app lists can show windows from that screen only or all open windows, according to preference.
- Where Baby Dragon is used alongside another Linux desktop, preserve a practical fallback and allow independently enabled shell surfaces where technically sensible. Ensure one owner for each system role rather than competing launchers, switchers or notification surfaces.

### Optional navigation islands

- Show Desktop is an optional movable control: one activation temporarily reveals the desktop, the next restores the previous windows. Preserve the familiar Super+D shortcut.
- Workspace switching is optional. When enabled, represent the user's existing workspaces with compact indicators (dots, numbers, or another consistent style); selecting one switches directly. Clicking the current workspace could open an overview. A context menu offers workspace creation/removal; scrolling can cycle if the user enables it. Avoid creating or displaying unused workspaces by default.
- Hidden-window eligibility should be controllable: provide an explicit per-app/window override for programs whose windows are ordinarily excluded from the bar or switcher. Keep overlays and background utilities hidden by default unless the user chooses otherwise.

### Background apps and tray icons

- The background-app area collects tray/status icons that need not permanently occupy the bar.
- Users can pin selected tray icons to a compact island, reorder them, drag them out again, hide unwanted icons, or move the island as a unit. Show overflow without crowding the bar.
- An optional discreet expansion control can reveal unpinned tray icons at the bar.
- When a background application is already running, prefer activating its existing tray interface rather than inadvertently launching duplicate instances. Allow an explicit app-specific preference if needed.

### Notifications

- Present each notification once by default; the activity island, notification center and optional banner should coordinate rather than compete.
- Let people decide which delivery surfaces they prefer, with a coherent notification history independent of temporary banners.
- Notifications support direct dismissal and a contextual control to quiet the originating app. A separate preference can suppress attention-only requests without suppressing meaningful messages.
- Keep notification preferences, per-app permissions, quiet/focus settings, and attention indicators together in Settings; reflect real state and avoid silently changing unrelated notification behavior.

## 10. Visual language — reference observations

The Smooth reference images show an appealing balance between familiar Apple-like floating surfaces and Google-like functional controls. We learn from the visual principles without reproducing screenshots, layouts, or exact colors.

- **Surface hierarchy:** softly rounded outer panels, smaller radii on inner controls, modest shadows and subtle boundaries. Use depth to distinguish a floating surface from its surroundings without surrounding everything with borders.
- **Controlled transparency:** dark and light surfaces can pick up subtle background tint, but text, icons and interactive states must stay readable over busy wallpapers. Offer an equally usable solid surface.
- **Consistent proportions:** a panel's width and height follow its contents; spacing, alignment, corner treatment and control sizes remain consistent even when panels differ in shape.
- **Restrained accent:** one accent identifies active controls, selection or an important action. Most backgrounds and controls are neutral; use meaningful status colors only when needed. Both light and dark designs follow the same hierarchy.
- **Clear selection:** use a visibly clear outline and accent treatment for keyboard focus or selection rather than a faint surface-color change alone.
- **Icon-first, not icon-only:** familiar symbols are prominent; concise labels are useful for application identities, settings whose meanings are uncertain, and accessibility. Leave out redundant decorative text.
- **Content-specific layouts:** quick controls use compact tiles and sliders, a launcher uses a simple app grid or list, and clipboard/capture prioritize visual previews. They look like parts of one system rather than identical boxes.

## 11. One product-wide design system

The visual language is a reusable design system across Baby Dragon, not a collection of isolated shell panels. A Files window, terminal, editor, player, Settings screen, and desktop panel should be instantly recognizable as belonging to the same family without being forced into the same layout.

### Shared visual foundations

**Design decision (2026-12-30):** use Material Design as the initial product-wide foundation, including familiar symbols, semantic color roles, component states, hierarchy and coherent spacing. Begin with solid, readable surfaces. A future glass treatment should be designed as a complete, optional visual layer across the product, using the same components, layouts and behavior, rather than as isolated transparency effects. Do not make the initial design depend on glass or blur.

- **Shape:** derive outer-window, panel, control, and pill geometry from a small set of related corner treatments (`Shape` scale in `bd-gui`). Not every surface needs rounded containers; use shape to clarify grouping.
- **Spacing and scale:** one shared spacing rhythm, consistent icon sizes, control heights and hit areas. Let density (`Density::Comfortable` / `Density::Compact`) and accessibility scaling adapt without changing the meaning or order of controls.
- **Typography:** a shared, readable type scale for content, secondary information, and necessary headings; titles should not overwhelm usable space. Terminal and editor monospaced content is independent of interface chrome.
- **Color and elevation:** assign semantic roles for canvas, panels, raised surfaces, text, accent, borders, and states. Neutral `Dark` and `Light` palettes serve as everyday defaults while Vesper themes remain available as personal identities.
- **Iconography:** Material Symbols Rounded (Apache 2.0) embedded in `bd-gui` via `IconAssets` for consistent UI control symbols across applications.
- **Three-way state rule:** hover is a temporary, subtle tonal lift; selected/active is a persistent accent-toned treatment with a clear marker when needed; keyboard focus is an explicit, high-contrast outline (2 logical pixels). Selected and focused can coexist. Hover must not look like selection, and keyboard focus must remain unmistakable over a selected or hovered control.

### Application window anatomy

- **Compact header:** a single restrained 42px header contains only useful app or document context, the familiar hamburger (`Icon::Menu`) control, and standard window controls. Routine toolbar actions may share the header where it stays clear; do not insert redundant titles or permanent rows.
- **Contextual menus:** place the hamburger on the left by default; exceptions must reflect the layout, not convenience. Put sidebar controls on the side of the actual sidebar. A hamburger expands familiar named menu groups (`File`, `Edit`, `View`, `Go`, etc.) inline in the existing header space, temporarily replacing only its own header region, without hiding unrelated navigation (`HeaderMenuState` in `bd-gui`). Menus open adjacent to their own labels, and dismissal restores the normal header and focus. Preserve dependable empty titlebar drag space. For a small command set, a simple anchored `header_menu_dropdown()` is preferred.
- **Navigation:** optional, resizable or collapsible sidebars are appropriate for Settings, Files, and other applications with meaningful hierarchy.
- **Density:** offer comfortable and compact density as a common preference; preserve recognizable arrangements and accessible targets at either density.
- **Window geometry:** use deliberately related outer and inner corner treatments. Outer rounding/clipping belongs to the window boundary, not individual content layers.

### Everyday application behavior

- Files: visible Back, Up and current location; Enter navigates. Omit redundant Go and Refresh controls. Ctrl+F reveals an on-demand filter. Places uses familiar icons alongside meaningful names; menu state cannot remove path/navigation. Preserve essential file workflows, including keyboard access, safe mutations, archives and removable storage.
- Player: search actual artist and song title first; album metadata and filename fallback are secondary, not an opaque primary filter. An artist search should make playing that artist easy.
- Video: menu rows use concise labels, current values and familiar selection/chevron affordances rather than repeating “Change.”

### Content-first media, reusable across apps

- Video is the picture, not a player surrounded by permanent toolbars. Floating controls are close to their purpose; they reveal on motion and disappear while watching, remaining available when paused, adjusting or choosing an action.
- Music is the library: a collapsible folder view, queue navigation, title/artist list, an on-demand search field and contextual row actions. Playing a filtered folder should continue through the matching songs. The Now Playing thumbnail and information, central transport and playback options are distinct compact islands; no duplicate artwork or permanent success strip.
- Reuse the original shared `bd-gui` media islands, semantic icons, accessible actions and interruptible motion. Do not construct separate control/theme systems for each app. Mature codecs, audio engines and platform services remain behind the interface.
- This is a practical design reference, not a mandate to hide essential actions. Keep keyboard shortcuts, focus, error feedback, accessibility and reduced-motion behavior intact.

### Implementation boundaries

- **`bd-theme`:** shared Material-based semantic roles and visual tokens, including default `Dark` / `Light` palettes and future complete appearance layers.
- **`bd-gui`:** shared controls, Material Symbols Rounded `IconAssets`, `Shape` / `Density` tokens, 3-way focus and interaction states, and `HeaderMenuState` inline menu primitives.
- **`bd-desktop`:** shell islands, launch/search presentation, contextual activity pill, quick settings, notifications and anchored panels consuming shared foundations.
- **`bd-compositor`:** window-management and rendering capabilities where needed (dodge-windows hiding, live window thumbnails/drag previews, outer-window clipping, and true backdrop blur). Do not block solid-first shared UI on compositor-dependent enhancements.

## 12. Practical polish and recovery

- **Preserve context:** dismissing a panel returns keyboard focus to its source; closing a menu returns the user to the previous task. A click outside a transient shell popover dismisses it without swallowing the ordinary target click. Hover-only controls retract when the pointer leaves their island, including when it leaves the entire layer.
- **Make outcomes visible:** every action has a clear result. Provide immediate feedback, meaningful progress for slow work, cancellation when possible, and a concise, actionable error when something fails.
- **Don't steal attention:** background updates, notifications and animations must not move keyboard focus, unexpectedly rearrange controls, or interrupt typing.
- **Progressive disclosure:** keep routine tasks prominent and secondary/advanced controls discoverable through predictable menus or Settings.
- **Responsive composition:** window resizing, display changes, differing aspect ratios and text scaling should cause intentional adaptation, not cropped controls or overlapping content.
- **Real-use quality check:** evaluate complete sequences across light and dark modes, keyboard navigation, and reduced motion.

## References

- [Style guide](style.md) and [Visual identity](visual-identity.md)
- [Roadmap](../ROADMAP.md) and [Screenshot gallery](screenshots.md)
- [Hull](https://github.com/vyeos/hull) (MIT): reference for spatially separated shell regions, concise system tiles, adaptive on-demand search and motion; its [motion module](https://github.com/vyeos/hull/blob/main/src/ui/anim.rs) informed timing and interruptibility. Baby Dragon uses its own implementation and visual language.
- [Reel](https://github.com/vyeos/reel) (MIT): reference for unobtrusive movie controls, content-first composition and contextual motion; implemented using Baby Dragon’s own shared design primitives.
- [Smooth](https://smoothapp.dev/) and its [project documentation](https://github.com/fursonek/smooth) (inspiration for modular shell interactions; original Baby Dragon implementation, no GPL code adopted).
- [Material Design color roles](https://m3.material.io/styles/color/the-color-system) and [Material Symbols](https://developers.google.com/fonts/docs/material_symbols) (Apache 2.0).
- [W3C text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

## First native-use decisions (2026-12-30)

- Floating windows are the everyday default; edge snapping is an explicit
  alternative to automatic tiling. Drag to a side for a half, a corner for
  a quarter, or the top edge to maximize. Show the exact usable-area preview
  before release; dragging out restores the prior floating dimensions.
- The shell is replaceable while ordinary apps stay open. Develop against a
  user-local binary overlay, restart an affected app, and keep signed repo
  packages as deliberate checkpoints. Compositor renderer-reset recovery is
  a separate reliability responsibility.
- The implementation should fit together like LEGO: isolate layout rules,
  rendering, service adapters, presentation components, and process
  lifecycles. Adopt other interfaces' good ideas as bounded behaviors;
  don't import a monolithic architecture simply to reproduce their style.

## 2026-12-31 · Runtime interaction decisions
- True fullscreen means the entire output, ignoring reserved bars. Split
  islands default to nonreserving dodge: maximize and snap use the full output
  when no other surface reserves space. A floating window hides only islands it
  actually covers, not transparent gaps or unrelated edges. Screen-edge reveal
  and an open popover temporarily keep the associated island above content;
  hidden islands do not intercept input. Revealing or dismissing an island never
  resizes the app. Explicit reserved panels remain an optional layout choice.
- Split's system island has separate Wi-Fi, sound, Settings, and session
  icons. Wi-Fi, sound and session all open the same unified Quick Settings
  panel; the gear opens full Settings. Separate icons leave an expansion
  point for individual context actions later without fragmenting the panel. Sound uses an
  immediate direct slider (click, drag, wheel); its speaker icon toggles mute.
- Logout directly initiates the normal app-close sequence, allowing apps to
  save their work and the pending logout to be cancelled. Keep confirmation
  for restart and shutdown, not routine logout.

- Product default appearance is Dragon: black surfaces, readable blood-red
  accent, and the supplied sleeping-dragon 4K artwork. Keep other themes
  and explicit wallpaper choices intact. No implicit settings writes.

- The Split dock responds to pointer proximity with subtle icon magnification:
  a slightly enlarged target and neighboring icons, with stable click centers,
  finite motion and reduced-motion support. Grouped windows reveal concise
  actual window title/icon/state cards above the dock, without stealing focus
  on hover. Clicking opens the actionable picker; right-click opens context
  actions. Real window-only thumbnails are a later compositor capability,
  not fake previews or cropped screen captures.
