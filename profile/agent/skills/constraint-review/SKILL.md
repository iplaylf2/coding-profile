---
name: constraint-review
description: "Use when deciding whether a rule, check, fallback, or caveat is needed, where it belongs, or what it covers."
---

# Constraint Review

## What happens without the measure?

What outcome matters, and what supports the need for it apart from
the proposed measure? If a requirement applies, which choices does it
settle and which does it leave open? If the original reason has gone
away, who still depends on the behavior?

Trace a concrete case without the measure. What would still hold?
Where could it fail, and who would be affected? What valid use could
the measure prevent? Let the consequences on each side determine
how much evidence to seek.

## Where does the guarantee hold?

Trace the condition from where it is established to where someone
relies on it. Which paths bypass the check? What can invalidate the
condition between those points?

Could the representation or operation ensure the condition directly?
If checks overlap, what does each catch independently? What difference
does the timing or location of a failure make to callers?

Consider proposed moves and removals together. What would still
guarantee the outcome on each path? How would a change to that
guarantee become visible? Omit or retire a measure when it has no
independent role.

## What would someone observe?

- For a test or rehearsal, which failure would it expose that current
  checks miss? Does the setup exercise the path that matters in use?
- For a fallback, when is the substitute usable? Can the recipient
  recognize when those conditions fail?
- For a caveat, what mistaken inference would change the reader's
  action? Could stating the applicable condition there prevent it?
