---
name: skill-design
description: "Use when creating, reviewing, or revising an agent skill, or testing when it loads and how it affects the work."
---

# Skill Design

## What would change with the skill?

Take a representative request. What can the agent already accomplish
with its usual context and tools? Where would domain knowledge, a
deliberate preference, or a specific procedure change the result?

For an existing skill, what decision was it meant to guide, and
whose needs matter to that decision? What in the request or prior
work supports that reading? Would an agent following the current
wording weigh those needs?

What warrants a change beyond the case that prompted it? A stated
preference can settle a choice. A single counterexample can expose a
faulty assumption. If an agent surprised you, what connects its choice
to the guidance? What else could explain the result?

As the agent and its tools improve, which instructions still help?
Have fixes for one case come to dominate unrelated work? What would
be lost if you removed the guidance or retired the skill?

## When should the agent load it?

What feature of the request makes the skill useful, even as part of a
larger task? Put that use early in the description. What work would
the agent expect from the name and description together? Where does
the body help it do that work?

If two skills fit, what distinct work would each contribute? Would a
single skill serve both uses? If installed alone, what inputs and
resources would each need? Which details could the agent load only
when it encounters a particular case?

## What should guide the work?

- Which decisions are settled? State the default and its scope. Where
  would changing a format or the order of operations break the result?
  Give precise instructions there.
- Which choices depend on evidence? Frame a question the agent can
  resolve from the task and its sources. Does the wording assume
  something the agent needs to establish? How would different answers
  change the work?
- What defines the allowed cases? Would the agent recognize a valid
  case outside the examples? Which details might it carry over from
  an example even when the task leaves them open?
- Which facts can the agent get from an authoritative source when needed?
  Keep sources that explain the author's choices in the design rationale
  for maintainers.

## Does it work?

What claim needs checking? Verify metadata and resource paths against
the runtime and local conventions.

For selection, what can the agent see before loading the skill? Try
paraphrases and nearby requests with a different intent using only
that information. To find out what the agent actually used, check
which version it loaded and how it applied the guidance.

For behavior, what outcome matters across different valid solutions?
What would a convenient measure of success miss? To assess a revision,
compare the same request under the old and new guidance. Which
decisions should change and which should stay the same?

- If the decision turns on reliability, how much do results vary
  with the same guidance? Repeat the task with each version or with
  the skill present and absent, keeping other conditions alike. How
  does the difference compare with variation within each group?
- To check whether a judgment transfers, try a task that played no
  part in shaping the guidance. Does the choice still fit when the
  setting changes? Does it change when a decisive fact changes?
  What previously successful use might regress?

If the only reason to revise the skill is an inconclusive comparison,
leave the guidance in place.
