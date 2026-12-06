---
name: project-structure
description: "Use when organizing project materials by responsibility, including when to split, merge, or remove files, where shared facts belong, and what a unit exposes to readers or callers."
---

# Project Structure

## Choosing Boundaries

Start with work the project needs to support. What do readers, callers,
or maintainers need to find, use, or change together?

- How are the entries at this level used? What qualifies a new entry
  to join a collection? Which jobs does the parent assign to particular
  entries? Try placing the next addition suggested by current work.
- What could someone use or change independently if these parts were in
  separate files? What context would they then have to piece back together?
- When a task takes someone across files, which parts express one decision?
  Would bringing them together make that decision easier to understand or
  change? If they shared a file, which parts would readers or callers
  still need to reach independently?

## Sources

When two places express the same rule or value, what sets it in each?
Could one change independently of the other? Give each shared fact one
maintained source in the unit that defines it.

A live view can link to that source or derive its contents from it. If a
record describes a past event, which dated observation or source revision
captures the state it needs?

If a directory already records which units exist, what does a separate
index contribute? Which choices about selection or order does it own,
and which entries would merely have to be kept in sync?

## Interfaces and Dependencies

- Through which entry point does a reader or caller find and use the unit?
  What must be visible there, and what can stay inside?
- What knowledge crosses the boundary, and in which direction? If one unit
  changes an internal detail, which other unit would have to change with it?
- What actually establishes a dependency suggested by the directory layout?
  If a chain of dependencies leads back to its starting unit, does the cycle
  interfere with the order in which the units must be ready or understood?

What work or information would be lost if a file disappeared? Move any
material that belongs elsewhere to its owner and update references that
can point there directly. What still depends on the file itself? A reader
may rely on a published path, or a tool may discover it by convention.
Remove the file when it has no remaining role.

After changing a boundary, follow the affected entry points to check that
readers and callers can find and use what they need.
