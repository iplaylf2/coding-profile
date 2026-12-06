---
name: project-text-redundancy
description: "Use when deciding what project text to record or generate given what agents can reconstruct on demand and what their tools already do. Also use to distinguish original from derived claims in software project records or check whether a tool enforces a written project rule."
---

# Project Text Redundancy

Start with the task as the agent receives it, without the passage.
Which details must the agent understand to choose an action and use
its result? Instructions for work a tool already performs can be
redundant even when the agent could not reproduce the steps unaided.
For knowledge the agent does need, a passage is redundant if the
agent can reliably recover its meaning from sources it can discover
at the point of use.

Even the only written account of a call chain can be redundant. Expect
the agent to trace code across packages, query tools, and reason over
the results when the question arises, even if it recurs. Report findings
needed only for the current task in the response. By default, omit or
remove a summary that only saves that search, provided no other task
or consumer depends on having that copy.

## What establishes the claim?

Work claim by claim. Identify where a value is chosen, a promise made,
or an observation recorded firsthand. That source contributes original
information. A claim is derivable if you can reconstruct its full
meaning from other sources for the relevant inputs and version. Either
kind of information can appear in code or prose. If a claim's basis is
unclear, what evidence would establish it?

If a decision changed, which representations would follow automatically
and which would need another edit to express the same decision? Trace
where a client gets a fallback that matches a schema default. A
conformance test may pin that value independently to detect a broken
promise to callers. If the contract and implementation disagree,
identify both before deciding which to correct.

## What work does the tool perform?

For a programmatic expression to take over work described in prose,
identify the step in the agent's workflow that executes it or uses it
as input under defined rules. What does that step produce or check?
Passing “release after approval” from a YAML field to an agent delivers
a natural-language instruction. Which release paths check approval and
stop if it is missing?

Before removing instructions a tool could replace, verify its effect
at the entry point the agent will use. For a choice left to the agent,
keep the part that supplies a basis it could not otherwise discover
when making that choice.

## What needs to persist in the project?

Judge related cuts together. Which source will still establish each
claim that matters after the edit? Code can establish a package's
current imports. A promise that it must work in an image without the
web package governs future changes. Preserve the source of that promise
and its reason. A passage that repeats them can go if its consumers
can reach the source when they need it. When evidence moves, update
references that rely on it.

A release tool may read a Markdown table at a fixed path, or a release
contract may require the project to ship it. Keep the required artifact
available at that interface. If replacing manual upkeep with generation,
check the output through the normal release path.

When the remaining sources cover every needed claim and the file itself
is no longer required, remove it and its index entries. Keep a pointer
when it changes where the agent acts, as when edits belong in the schema
that generates a client.
