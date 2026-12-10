---
name: iterative-enhancement
description: "Use when designing or developing a product or system in successive passes and feedback from a sketch or working version can guide what to change next."
---

# Iterative Enhancement

## Choose the next pass

Use the requirements, sketch, or working version to trace a task from
its starting point to the outcome a user or caller needs. When resuming,
check which steps work today and which still rely on an assumption.
Choose a pass that lets someone complete a useful part of the task or
answers a question that would change the design. Size the pass so
someone can judge the result, even when that takes changes in several
places.

Look ahead where a choice would be costly to undo. If two known uses
make different demands on the same data or interface, work through
both before settling it. A local, reversible detail can wait until it
affects the use or decision at hand.

## Try the change

Walk through a proposed design from the user's point of view. At a
handoff, what can each participant supply, and can the recipient tell
what to do next? When a decision turns on a guarantee, check it with
the person or system responsible for it. If it remains uncertain,
show which outcome depends on it.

In development, extend the working version through the entry point its
callers use. Try an input that would reveal whether the change had its
intended effect. While a dependency is unavailable, a substitute can
let the caller try the surrounding behavior. Keep its assumptions
within the part it replaces and its limits visible at the point of use.

## Use what the pass revealed

What did the walkthrough settle or the working version let someone do?
If that fulfills the request, the work can end here. Otherwise, use
what you learned to choose which remaining outcome to pursue next.

For example, a customer requests a booking, loses the reply, and
tries again. If the service recorded one reservation but the customer
cannot find it, improve how they retrieve the confirmation. If it
recorded two, change how it handles the retry. Try the sequence again
from the customer's booking screen.

If a promised behavior must wait, keep it open where the project
plans the remaining work. Identify what would unblock it and what a
caller would observe once it works. When that condition is met,
deliver the behavior and verify it through the caller's intended
entry point.

If another use has to work around an earlier choice, consider the uses
together. Would changing the shared data or moving a responsibility
make both easier to support? Before retiring an earlier path, trace who
still uses it. Preserve the behavior they rely on and remove what
served only the earlier pass.
