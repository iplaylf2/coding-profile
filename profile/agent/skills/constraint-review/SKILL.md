---
name: constraint-review
description: "Use when deciding whether a rule, check, fallback, or caveat is needed and where it would work."
---

# Constraint Review

## What difference would the measure make?

What outcome matters, and what supports the need for it apart from
the proposed measure? If a requirement applies, which choices does it
settle and which does it leave open? If the original reason has gone
away, who still depends on the behavior?

Try a case the measure would change. What could go wrong without it?
What valid use could it prevent? Let the consequences on each side
determine how much evidence to seek.

## Where does the guarantee hold?

Trace the condition from where it is established to where someone
relies on it. Which paths bypass the check? What can invalidate the
condition between those points?

Could the representation or operation ensure the condition directly?
What would another check catch independently? If a check belongs closer
to the point of use, which consumers would a move leave uncovered?
If the check can be removed, what guarantees the outcome now? How
would a change to that guarantee become visible?

## What would someone observe?

- For a test or rehearsal, which failure would it expose that current
  checks miss? Does the setup exercise the path that matters in use?
- For a fallback, when is the substitute usable? Can the recipient
  recognize when those conditions fail?
- For a caveat, what mistaken inference would change the reader's
  action? Could stating the applicable condition there prevent it?
