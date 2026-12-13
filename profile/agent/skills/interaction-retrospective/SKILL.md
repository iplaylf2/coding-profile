---
name: interaction-retrospective
description: "Use when deciding what an agent should learn from an interaction or user correction for future tasks."
---

# Interaction Retrospective

## What could the agent know at the time?

Which choice affected the outcome? What evidence and guidance were
available then? What became clear only after the user responded?

What did the user accept or correct this time? What did they explicitly
ask to carry forward, and over what scope? When inferring a preference,
which observations support it independently and which revisit the same
decision?

## What would help next time?

Replay the choice with the proposed change. Would the agent have seen
it in time? What would it have done differently?

If guidance already existed, what shows whether the agent saw it and
how it applied it? A useful rule may have been out of reach. Following
a rule and getting a poor result may expose a problem in the rule or
the tool.

Where would the lesson apply again? In what similar case would a
different choice be appropriate? What would let the next agent tell
the cases apart?

If the evidence supports only a local correction, leave broader
guidance alone. For a lasting lesson, which instructions reach the
agent at that point and match the scope of the lesson? What other
tasks would the change affect? Express the lesson in terms that make
sense without the conversation. If no suitable place exists, what
recurring need warrants a new one? A recommendation can stand on its own.
