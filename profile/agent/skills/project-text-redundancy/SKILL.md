---
name: project-text-redundancy
description: "Use when pruning or avoiding redundant repository text for agents, distinguishing original from derived claims in software project records, or checking whether a tool enforces a written project rule."
---

# Project Text Redundancy

Expect the working agent to search its checkout, trace dependencies across
packages, and query project tools. Omit or remove hand-maintained accounts
of facts it can reliably recover this way. Give one-off findings in the
task response. Keep a second representation only for a concrete agent
task, a tool that consumes it, or an established project obligation.

## What establishes the claim?

Identify where a value is chosen, a promise made, or an observation
recorded firsthand. That source contributes original information. A
claim is derivable if you can reconstruct its full meaning from other
sources for the relevant inputs and version. Either kind of information
can appear in code or prose.

Matching defaults in a schema and a client establish agreement for that
version. Trace the build to see whether it reads the schema field when
it writes the fallback. A conformance test may pin the same default
independently to detect a broken promise to callers. If the contract and
implementation disagree, identify both before deciding which to correct.

## Who interprets the rule?

A tool evaluates a programmatic expression according to defined rules.
A person or agent interprets the meaning of a natural-language instruction.
A runner can read “release after approval” from a YAML field and pass
those words to an agent. Trace which release paths check approval and
stop if it is missing. Keep the part of the instruction that still
governs an agent's decision.

## What depends on keeping it?

Judge related cuts together. For a proposed cut, name the source the
agent can still query after the edit and the part of the passage it
replaces. An import graph can replace a list of the job runner's imports.
If the same passage requires the runner to work in images without the
web package, keep that requirement and its reason. When a claim or its
supporting record moves, update the reference so the evidence remains
reachable. If a claim's basis is unclear, identify what would settle it.

Trace consumers that will still exist after the edit. A release tool may
read a Markdown table at a fixed path, or a release contract may require
the project to ship it. Keep the required artifact available at that
interface. If replacing manual upkeep with generation, check the output
through the normal release path.

Remove the whole file and its index entries when a query replaces
everything they contribute. Keep a pointer when it changes where the
agent acts, as when edits belong in the schema that generates a client.
