# Motion and responsive behavior

**Active design direction.** Describe the character and behavior of motion, not numerical timings or implementation constants. Apple-like motion is immediate, natural, smoothly interruptible and quiet. Movement communicates what changed, where it came from and what it belongs to. A polished desktop doesn't feel heavy or intrusive. It should be delightful when it moves and invisible when still.

## Motion of a continuous surface

With our GPU-accelerated GPUI foundation, design changes in focus as continuous transformations of visible work, not arbitrary page replacements. Supporting regions can recede while focused content grows or rearranges. Anchor related representations to their source and preserve their identity and state throughout. A good transition establishes what moved, what stayed and where the person is now. Separate navigation remains appropriate for genuinely different work; do not force a morph between unrelated tasks or animate merely to demonstrate rendering. Idle surfaces remain still.

## Shared motion language

| Transition | Intent |
| --- | --- |
| Press / hover / selection | Immediate local acknowledgement, gentle emphasis, stable target |
| Reveal / enter | Emerge from the logical anchor without startling the user |
| Morph / expand | Preserve continuity between compact and expanded forms; nearby content stays put |
| Reverse / leave | Recede toward the origin; reverse smoothly from the actual current value |
| Handoff / detach | Keep the same activity/state while presentation changes between surfaces |
| Notification / progress | Briefly request appropriate attention; no permanent attention-stealing motion |

Use a small shared motion vocabulary in bd-gui: feedback, reveal, morph and leave should feel related everywhere. Movement has a natural beginning and end, responds immediately to changes in intent, and never feels abrupt or exaggerated. Choose the actual curves and speeds in the implementation by observing the live desktop; this design does not prescribe timings, numerical ranges or animation formulas. Pointer and touch transitions follow their visible origin; keyboard-invoked surfaces may appear immediately when a transition would delay interaction. Typing and focus are ready on invocation, not at animation completion. Honor user feedback and reduced motion.

## State continuity

- Every transition is derived from a current value, target and state. Retarget immediately on new input, including reversal halfway through; avoid resetting to original start or queueing animations. Preserve velocity continuity where appropriate.
- Update geometry, opacity, clipping and hit testing from compatible samples of the same transition. Never snap at animation end, pop to an unrelated edge, intercept on a fully hidden surface or show input targets that have no visual counterpart.
- Keep clickable target centers stable for dock/nearby tools; use gentle magnification ripple without shifting neighbors. Resize only intended surface. Reveal overlays should not reflow or resize an ordinary/fullscreen app.
- Visual handoff to a new app/window preserves task identity, state and focused/selected content. Coordinate readiness; fail gracefully rather than blanking or showing duplicate disconnected panels.
- Don't delay UI response while waiting for real service work. Show a meaningful pending state, separate data updates from animation, cancel stale work.

## Performance and accessibility

Animations must be driven by elapsed time and actual frame presentation, not fixed per-frame increments. Only request frames while moving/needed; stop when settled. Avoid polling and synchronous service or file work in render paths. Use bounded layout work and virtualized content where needed. Respect display refresh and DPI, do not assume a single 60 Hz monitor. Observe actual frame pacing and resource use on representative hardware, including 4K and high-refresh displays, not just a video that looks smooth.

Reduced motion replaces large travel/morphs with immediate or restrained transitions while preserving state and feedback; no loss of functionality. No flashing or attention-stealing looping animation. Input, keyboard, focus and assistive access must work during transitions, not wait for them to finish. Default should be smooth and consistent without a user having to tune every duration.

## Acceptance tests

- Rapid hover across multiple icons, then leave/re-enter; no stuck tooltip, focus steal, or click-target movement. Launch feedback ends when the actual window arrives or the launch fails, never endlessly bouncing.
- Open, reverse and reopen islands before animation ends; no jumps, stale content, orphan layers or double panels.
- Hover anchor and cross into preview, click outside, press Escape, switch workspaces, maximize/fullscreen, reveal edge; correct hit regions and focus restoration.
- Open/detach/reattach where supported, retaining selection/draft/playback/scroll state.
- Test reduced motion, real input at varying sizes/scaling and actual CPU/GPU idle after settle.

Capture short genuine screen recordings of before/after and frame timing if useful. A smooth isolated demo is not proof of smooth daily use. Fix shared primitives once, then consume them consistently rather than bespoke per-app animations.
