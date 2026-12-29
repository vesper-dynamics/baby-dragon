# Baby Dragon visual identity

The component marks use a consistent 96×96 scalable tile in the Vesper family:
dark #171321, border #342942, lavender #bd9bf4, and light #f4f0fc.
A semantic mark indicates the repository's role, rather than using a generic
initial or implying all components are standalone applications. Each repository
owns its SVG at assets/repo-mark.svg and its README shows the local mark.

Existing mascot and approved Concept B artwork belong to their respective
applications and are not replaced by the repository symbols. A standalone app
may stage its repo mark as an interim scalable XDG application icon under its
own stable application ID where approved artwork is not present. Raster art
may be staged for the supplied sizes. No packaging script installs anything
unless an explicit prefix is selected.

From this repository's checkout, run `./scripts/marks` after a deliberate mark
update. It reads the registered sibling repositories, accepts only bounded,
static vector shapes, and produces assets/suite-marks.svg without fetching
external images. `./scripts/check` verifies the checked-in atlas. The map
pins capture the exact sibling revisions, so marks, README links and launch
assets can be reviewed together.

## Public project pages

Show the software before explaining the implementation. Application READMEs
lead with the approved application icon, one useful description, honest
development status, a genuine screenshot and a short way to run it.
Keep the reusable repository mark available in the README for the family
atlas. Library READMEs can prioritize reusable APIs and architecture.

Use real running software in isolated, synthetic fixtures for screenshots.
Do not publish private home paths, documents, media, command histories,
process inventories, credentials, or the physical host session. State what
the image demonstrates and whether its example values are synthetic. Use
the established Vesper appearance and approved art, not fabricated UI or
unverified production claims. The integration page's [gallery sources](screenshots.md)
record the exact owning commit and original capture. Refresh gallery copies
only from deliberately reviewed source screenshots.
