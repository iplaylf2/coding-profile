---
name: model-guided-review
description: "Use when a reader needs to understand what a design represents or how its rules distinguish cases, including when the model is implicit in prose or spread across sources."
---

# Model-Guided Review

## What the reader needs to distinguish

Start with the reader's question or a use the design promises to support.
If the answer is already in a data structure, rule, or observed sequence,
show the part that settles it and explain what follows.

When the reader would have to piece the model together, follow one use
across the sources. What stays the same? What can vary independently?
Show the relationship in a form the reader can apply to another case.
Use the source's terms, point to what supports your reading, and mark
assumptions that would change the answer.

For example, a rule says “publish approved articles.” Suppose revision 1
of article A is approved and revision 2 arrives. `Approval(A)` names the
article. `Approval(A, 1)` also names the revision that received approval.
The rule leaves open whether revision 2 needs fresh approval.

## What the model establishes

Compare what the model allows with a stated promise or a use that depends
on it. If two situations need different responses, can the caller tell
them apart? If a record admits a combination the contract excludes,
check whether any operation can produce it. When a case reveals a
difference between versions or plausible readings, trace it through each.

The dependency paths `A → B → D` and `A → C → D` show that B and C
share prerequisite D. To decide whether building A can run D twice,
check how the scheduler handles a shared target. To find out how often
D ran in yesterday's build, check that build's execution log. If the
deciding evidence is missing, say what the model establishes and what
would settle the open question.
