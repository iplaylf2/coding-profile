---
name: project-text-redundancy
description: "Use when deciding what project text to keep or generate, what agents can derive, or which written rules tools can check or enforce."
---

# Project Text Redundancy

## Who needs the passage?

Who uses the text, and what will they have at hand? A table an agent
can reconstruct from source may be essential to an offline reader.

For agent instructions, what would the agent decide or interpret
differently without the passage? What can it reliably recover for the
relevant inputs and version from sources it could discover on its own?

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

## Which rules could the project check or enforce?

Which rules still depend on someone remembering them? What facts
distinguish a violation from a valid exception, and when are they
available? Prefer encoding stable rules where the project already
defines the allowed choices. What would the check save relative to
the cost of keeping it accurate?

Can a type or schema rule out invalid states? What can a static check
establish from code or configuration alone? A tool can flag an import
of a network library. Would banning it also exclude optional online
features? If the promise is offline use, which operations would you
test without network access? What would a passing test leave open?

If the decision depends on live data, where can the operation enforce
it? A pipeline that forwards “release after approval” to an agent still
relies on the agent. Which paths check that the release has approval
and stop if it is missing?

Verify what runs at the entry point in use. What triggers the check?
What happens on failure? For a new check, try a violation and a
nearby valid case through that entry point.

## What still needs words?

Once coverage is clear, remove instructions for work the tool takes
over. Who still needs to run the tool or act on its result? Keep the
guidance, reasons, and exceptions they need to make that choice.

Give each decision one maintained source. Where can readers follow a
link, and where must the text stand alone? If a release must ship a
table at a fixed path, can it be generated from that source? Verify
the artifact through the normal release path.

Consider the cuts together. Can each consumer still find what it needs?
Update references and remove files and index entries that have lost
their purpose.
