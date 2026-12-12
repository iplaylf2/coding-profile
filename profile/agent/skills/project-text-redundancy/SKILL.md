---
name: project-text-redundancy
description: "Use when deciding what project text to keep or generate, what agents can derive, or which written rules tools enforce."
---

# Project Text Redundancy

## What would the agent miss without the passage?

Start from the task as the agent receives it. What must it know to
choose an action or interpret the result? Which sources could it
discover then, without clues from the passage? Can it reliably recover
the same meaning for the relevant version and inputs?

Expect the agent to trace code across packages and query tools on
demand. If a summary only saves that investigation, omit or remove it
by default, even when the question recurs. Give one-off findings in
the response. Keep a pointer when it changes where the agent acts,
as when the target of an edit is the schema that generates a client.

## What establishes each claim?

Where was a value chosen, a promise made, or an observation first
recorded? Either code or prose can be the original source. Which
passages express the same decision even if their details differ?
Which could legitimately change independently?

Code can show which packages a module imports today. A promise to
keep it usable in a minimal image governs future changes. Even a test
that repeats a default may independently protect a promise to callers.
If sources disagree, establish what each represents before choosing
which to amend.

## Which work does a tool take over?

At the entry point the agent uses, what actually executes, and what
choice remains? Verify the tool's effect before cutting instructions.
The agent need not be able to reproduce a step the tool performs.
What information does it still need to make the remaining choice?

A pipeline that passes “release after approval” to an agent delivers
an instruction. Which release paths check for approval and stop when
it is missing?

## What needs to stay at each entry point?

If one decision changes, which copies need a manual edit and which
update automatically? Give the decision one maintained source. Where
can readers follow a link to it, and where must the text remain
usable on its own?

If a tool reads a table at a fixed path or a release must ship it,
preserve that interface. When replacing manual upkeep with generation,
check the resulting artifact through the normal release path.

Consider the cuts together. Can each consumer still find the source
of each needed claim and its rationale? Update references when it
moves. Remove files and index entries that have lost their purpose.
