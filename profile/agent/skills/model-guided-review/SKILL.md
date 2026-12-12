---
name: model-guided-review
description: "Use when explaining what a design represents or checking which cases its data and rules can distinguish."
---

# Model-Guided Review

## What distinction matters?

Start with the reader's question or a use the design promises to
support. If a record, rule, or observed sequence settles the question
directly, show the relevant part and what follows.

If the model is implicit or spread across sources, trace one use in
the project's terms. What keeps its identity? What can vary independently?
Show the relationship in a form the reader can apply to another case.
Point to the evidence and mark assumptions that affect the answer.

## Which cases should the design tell apart?

When two situations call for different responses, could they leave
the same record or look identical to the caller? When the design
distinguishes two states, what decision, later transition, or question
about the past depends on keeping them distinct?

If two readings or versions differ, find a case that exposes the
difference and trace it through both.

Does “publish approved articles” require fresh approval after an edit?
Suppose a reviewer opens revision 1 and the author saves revision 2
before the reviewer clicks Approve. `Approval(article)` leaves the
revision unspecified. `Approval(article, revision)` can name either
one. Does the operation record the revision displayed to the reviewer
or the latest one at the time of the click? Which revision does the
publisher check?

## What would establish the claim?

A representation may admit a state the contract excludes. Which
operations can reach that state, and which preserve the contract?
What would show whether it occurred in a particular run?

For example, the paths `A → B → D` and `A → C → D` share prerequisite D.
Whether D can run twice depends on the scheduler. How often it ran
yesterday is a question for the execution log. If evidence is missing,
state what the model establishes and what would settle the open question.
