---
name: iterative-enhancement
description: "Use when designing or developing a product or system in successive passes, choosing what to refine next and how it should work at its normal entry points."
---

# Iterative Enhancement

Start with the outcome and who needs it. Use the requirements, prototype,
or existing product to trace a concrete use across the work in scope
before detailing any one part. Choose a pass that helps the user
complete that work or answers a question that would change what to
build. Take related changes together when only their combination gives
useful feedback.

Examine a design handoff from both sides. What can each participant
supply or guarantee? If two outcomes call for different actions, show
how the recipient can tell them apart. When a guarantee is unsettled,
show which outcome depends on it. A participant can supply a capability
in one interaction and depend on another in the next. When ownership
is unclear, what do callers need from the two parts together?

Look ahead where a mistake would be costly to undo. If another known
use makes different demands on the same interface or stored data, work
through both before choosing a design. If the choice turns on what a
dependency can guarantee, check it directly. Details that can still
change locally can wait.

In development, extend the working version at the caller's normal
entry point. While a known dependency is unavailable, a substitute can
serve that caller. If replacing it would require callers to change or
saved data to be converted, consider a narrower substitute or, when
feasible, connect the dependency in this pass. Make unavailable
operations clear at the point of use.

Revisit the original use. Walk through the revised design or exercise
the working version at its normal entry point. What can the caller do
now, and what still gets in the way? Let that guide the next pass.

If a later use has to work around an earlier choice, consider the
known uses together. Change the substitute if it caused the difficulty.
Revise the design if the uses call for a different division of
responsibilities. Keep the behavior callers rely on and remove
superseded paths. If callers or saved data still need an old path,
identify what would allow you to remove it.

For example, two document packages can contain different images named
`cover.png`, so an editor's renderer asks the open document to resolve
the name. While the loader is being built, use Open and Preview with a
sample document that supplies its own image bytes. Once the loader is
ready, try both packages with those commands. Each preview should show
its own cover.
