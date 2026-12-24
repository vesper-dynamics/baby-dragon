# Writing software others can change

Start a module with a short statement of responsibility. A reader should know what it accepts, what it returns and which effects belong elsewhere. Keep public Rustdoc close to the interface. State units, ownership, bounds, error behavior and a minimal example where useful.

Give names to the values a reviewer would otherwise have to infer. Separate validation, work and commit with blank lines. Use comments to explain why order matters, why data is excluded or what would break if a guard disappeared. Delete commentary that simply narrates the next line. Keep transformations readable before formatting.

Use stable Rustfmt with each repository's settings. Keep Python and shell scripts readable with named functions, explicit errors and short control flow. Limit a source slice by behavior. A file-size target alone does not make a design understandable.

## Review checklist

- Can a human reproduce this from public inputs and one test?
- Are units and coordinate systems clear, including zero-based steps and one-based execution numbers?
- What happens on cancellation, partial input, stale data or invalid UTF-8?
- Who is authorized to read, stage, execute or write?
- Which source of truth changes, and how does the next reader find it?
