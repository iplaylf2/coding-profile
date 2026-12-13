---
name: iterative-enhancement
description: "Use when feedback from a sketch or working version should guide successive rounds of design or development."
---

# Iterative Enhancement

## What would the next pass settle?

Follow the intended task from the user's or caller's starting point
to the requested outcome. What can they do now? Where does success
still depend on an assumption?

Choose a pass that delivers a useful part of the task or answers a
question that would change the design. What could someone try afterward
to judge the result? That may take changes in several places.

Which choices would be costly to undo? If known uses make different
demands on a shared interface or record, work through them together
before settling it. Leave reversible details open until they matter.

## What would change the next decision?

In a walkthrough, what can each participant supply at a handoff? Can
the recipient act on it? Check a crucial guarantee with the person or
system responsible for it. If it remains uncertain, which outcome is
still in doubt?

In development, extend the working version through the caller's usual
entry point. Try a case whose possible outcomes suggest different
changes. If a customer loses a booking reply and retries, check both
the reservations and what the customer sees. Two reservations point to
retry handling. One reservation the customer can't find points to
confirmation retrieval. Try the sequence again after the change.

If a dependency is unavailable, what could a substitute demonstrate?
What still needs the real dependency? Would switching to it require
changes to callers or saved data? If you use a substitute, keep its
assumptions local and its limits visible to the caller.

## What remains to deliver?

Compare the result with the requested outcome. What did this pass
settle? If the request is still open, use what you learned to choose
and carry out the next feasible change.

If a new use needs a workaround, what makes it necessary? Compare the
uses. Which differences can stay local? Would changing a shared record
or moving a responsibility serve both uses better?

Who still relies on the earlier path? Preserve the behavior they need
and remove what served only the previous pass.

If a promised outcome must wait, keep the commitment open. Use the
project's plan for remaining work when it has one. What would unblock
the outcome, and what would the caller observe once it works? When
that condition is met, deliver and verify it through the intended
entry point.
