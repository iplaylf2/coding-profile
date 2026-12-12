---
name: project-structure
description: "Use when deciding how to split, merge, or remove files and modules, where shared facts belong, or what interfaces to expose."
---

# Project Structure

## What belongs together?

Try a change the project needs. Where does the same decision send a
maintainer back and forth between files? What would become easier if
those parts lived together?

If the parts lived in separate files, what could someone find, use, or
change independently? Which details would still have to change together?
What context would a reader have to reconstruct?

At the proposed boundary, try placing the next addition suggested by
current work. What makes it a peer of the other entries? Which choices
belong to the collection as a whole?

## Who owns the decision?

If a value appears twice, what sets it in each place? Could the two
legitimately change independently? Give each shared fact one maintained
source in the unit that defines it.

- When another view must stay current, can it link to or derive from
  that source? When it records a past event, which observation or
  revision captures the state it needs?
- If a directory already defines membership, what does an index add?
  It may own the selection or order in which people see those entries.

## What depends on the boundary?

Which entry points do readers and callers use? What needs to be visible
there? If an internal detail changes, who else has to know? Trace actual
dependencies. If they form a cycle, how does it affect the order in
which the parts must be ready or understood?

After moving a file's contents to their owners, update references that
can point there directly. Who still needs the path itself? Check for
published links and discovery by convention. Remove the file when it has
no remaining role. Follow the affected entry points to verify that
readers and callers can still reach what they need.
