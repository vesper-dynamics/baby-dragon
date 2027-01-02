# Writing software others can change

[bd-skills](../bd-intelligence/skills.md) provides the shared engineering, UX and
testing foundations. These review examples complement that guidance.

Start a module with a short statement of responsibility. A reader should know what it accepts, what it returns and which effects belong elsewhere. Keep public Rustdoc close to the interface. State units, ownership, bounds, error behavior and a minimal example where useful.

Give names to the values a reviewer would otherwise have to infer. Separate validation, work and commit with blank lines. Use comments to explain why order matters, why data is excluded or what would break if a guard disappeared. Delete commentary that simply narrates the next line. Keep transformations readable before formatting.

Use stable Rustfmt with each repository's settings. Keep Python and shell scripts readable with named functions, explicit errors and short control flow. Limit a source slice by behavior. A file-size target alone does not make a design understandable.

## Independent versioning

Each application and library has an independent plain semantic version in its
Cargo manifest. Versions describe compatibility and meaningful release
checkpoints, not individual commits. Use no suite-wide version bump or
`-dev` suffix. Documentation-only changes need no source version change.

For shared packages before 1.0, compatible improvements use patch versions;
an incompatible public API change advances the minor version. At 1.0 and
above, ordinary SemVer major, minor and patch conventions apply. A first-party
path dependency specifies the compatible Cargo caret range with the minimum
version providing the required API:

| Requirement | Compatible versions | Next incompatible boundary |
| --- | --- | --- |
| `^0.5.0` | `>=0.5.0, <0.6.0` | `0.6.0` |
| `^0.1.0` | `>=0.1.0, <0.2.0` | `0.2.0` |
| `^1.2.0` | `>=1.2.0, <2.0.0` | `2.0.0` |

For `0.0.x`, Cargo treats a patch advance as a compatibility boundary.
Maintain each lockfile and the central revision map to reproduce the exact
integration checkpoint. A compatible library update may require refreshing
consumer lockfiles and rebuilding linked binaries, not changing their own
source versions or manifest requirements. A breaking API change requires a
coordinated consumer migration and verification. Keep unrelated external
dependency versions unchanged in a versioning-only pass.

Source versions and build snapshot identifiers are distinct. The
[Arch package workflow](arch-packages.md) records exact source closures and
maintains its existing snapshot version order; publishing or installing
packages is a separate operation.

## Review checklist

- Can a human reproduce this from public inputs and one test?
- Are units and coordinate systems clear, including zero-based steps and one-based execution numbers?
- What happens on cancellation, partial input, stale data or invalid UTF-8?
- Who is authorized to read, stage, execute or write?
- Which source of truth changes, and how does the next reader find it?

## Interface verification

The shared [UX design](../bd-ux/overview.md) describes the experience. Use shared components and exercise actual user interactions in empty and populated views, varied window sizes, keyboard and pointer input, appearance changes and error recovery. Graphical verification uses [bd-testkit](https://github.com/vesper-dynamics/bd-testkit). Capture real isolated fixtures, not mockups, as implementation evidence.
