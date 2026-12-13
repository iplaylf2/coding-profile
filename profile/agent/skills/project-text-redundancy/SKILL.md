---
name: project-text-redundancy
description: "Use when deciding what project text to keep given what agents can derive, or which written rules tools can check or enforce."
---

# Project Text Redundancy

## What would the agent miss without the passage?

Start from the task as the agent receives it. What must it know to
choose an action or interpret the result? Without clues from the
passage, which sources could it find at that point? Can it reliably
recover the same meaning for the relevant inputs and version?

Expect the agent to trace code and query tools on demand. Omit or
remove summaries that only save that investigation, even when the
question recurs. Give one-off findings in the response. Keep a pointer
when it changes where the agent acts, as when edits belong in the
schema that generates a client.

## What establishes each claim?

Where was a value chosen, a promise made, or an observation first
recorded? Either code or prose can be the original source. If the
decision changed, what else would need a manual edit, even if expressed
differently? Which claims could legitimately change independently?

What describes today's behavior and what governs future changes?
A test that repeats a default may independently protect a promise to
callers. If sources disagree, establish what each represents before
choosing which to amend.

## What work can tools take over?

Trace the paths a written instruction covers. Which steps run
automatically on each path? Which rules still depend on the agent
remembering them?

Prefer encoding stable rules where the project defines the allowed
choices. What would a check save relative to the cost of keeping it
accurate?

What facts distinguish a violation from a valid exception? Which
can a type, schema, or static check establish? What would a test
demonstrate, and what must the operation check each time it runs?

Suppose a release requires approval of the exact revision. A pipeline
that only passes this instruction to the agent leaves the check to
the agent. A schema can require an approval ID. Which release paths
verify that the approval covers this revision and stop if it doesn't?

Verify what triggers the check and what happens on failure. For a
new check, try a violation and a nearby valid case through the entry
point the agent uses.

## What still needs words?

When a tool takes over a step, drop the instruction to do it by hand.
If only some paths still require that step from the agent, narrow the
instruction to those paths. What guidance, reasons, or exceptions
does the agent need to invoke the tool or act on its result?

Give each decision one maintained source. If a tool or delivery
contract requires a copy, can the project generate it from that
source? Verify the content, format, and path where the copy is used.

Consider the cuts together. Can the agent still find each needed
claim and its rationale starting from the task? Update references and
remove files and index entries that have lost their purpose.
