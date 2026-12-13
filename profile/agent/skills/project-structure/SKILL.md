---
name: project-structure
description: "Use when deciding how to split, merge, or remove files and modules, where shared facts belong, or what interfaces to expose."
---

# Project Structure

## What belongs together?

Try a task the project needs to support. What needs to be read or
changed together? If one decision sends a maintainer back and forth
between files, what would bringing those parts together save?

Keep the parts of one decision together by default. What would a
separate file or module let someone find, use, or change independently?
Which parts would still have to change together? What context would
a reader have to reconstruct?

For a collection, what makes the entries peers? Which choices belong
to the collection as a whole? If the current work calls for another
entry, where would it fit?

## Who owns the decision?

If a value appears twice, what sets it in each place? Could the two
legitimately change independently? Give each shared fact one maintained
source in the unit that defines it.

- When another view must stay current, can it link to or derive from
  that source? When it records a past event, which observation or
  revision captures the state it needs?
- If a directory already defines membership, what does an index add?
  Does it determine which entries to include or in what order?

## What depends on the boundary?

Which entry points do readers and callers use? What needs to be visible
there? If callers went directly to the owner, what knowledge or
coordination would they take on? If an internal detail changes, who
else has to know?

Trace actual dependencies. If they form a cycle, how does it affect
the order in which the parts must be ready or understood?

After moving a file's contents to their owners, update references that
can point there directly. Who still needs the path itself? Check for
published links and discovery by convention. Remove the file when it has
no remaining role. Follow the affected entry points to verify that
readers and callers can still reach what they need.
