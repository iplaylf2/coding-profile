# Agent Profile

Use this guide to maintain the reusable agent skills and synchronize them
with the host.

## Structure

- Each directory under [skills](skills/) contains a skill that can be used
  on its own with its declared inputs. Its entry point is `SKILL.md`. Use
  the directory name as the front matter `name` and render it in title form
  as the H1. Keep any bundled resources in the skill directory.
- The [synchronization rules](content-hub.yaml) define which paths are
  deployed and where.

## Skill Design Contract

Each skill contributes domain knowledge or records how this profile chooses
among reasonable alternatives. Keep a preference with the decision it settles.
When a task depends on a fact maintained elsewhere, use its authoritative
source. General collaboration, compatibility review, and migration planning
belong to the surrounding task.

Reserve front matter for identity and discovery. Use a concise task or
domain name and describe when the skill adds value within a larger request.
Write the body in this profile's own terms. Say what the agent should
notice and how that affects its choice. State each chosen default and its
scope. Use open questions for decisions that depend on evidence and exact
instructions where a tool or format requires them. For guidance on scope
and on testing selection and behavior with representative requests, see
[Skill Design](skills/skill-design/SKILL.md).

## Design Influences

To keep the agent focused on the task, document outside work that shaped
a skill here. Explain the choice it influenced and link to the passage
or example a maintainer would need to revisit it.

[Model-Guided Review](skills/model-guided-review/SKILL.md) asks what a
recorded value means in its domain. The distinction between an approval
that names an article and one that also names its revision illustrates
the approach to interpreting data in
[_How to Design Programs_, figure 15 and the accompanying examples](https://htdp.org/2024-11-6/Book/part_one.html#%28counter._%28figure._fig~3adata-info%29%29).
The skill's advice to check which operations maintain a promised
condition draws on
[MIT's account of how operations preserve representation invariants](https://web.mit.edu/6.031/www/sp22/classes/11-abstraction-functions-rep-invariants/#invariants).

[Design Rationale](skills/design-rationale/SKILL.md) keeps a decision and
its sources together so a maintainer can trace the choice after the working
conversation ends. We adapted [Gemini Notebook's practice of retaining citations in saved notes](https://support.google.com/gemininotebook/answer/16179559).
The skill also asks why a borrowed idea fits the project, a question drawn
from the [Rust RFC template's guidance on prior art](https://github.com/rust-lang/rfcs/blob/main/0000-template.md#prior-art).

[Writing and Editing](skills/writing-and-editing/SKILL.md) asks what a
piece must supply given what its reader already knows. That question
draws on [Google's guidance on audience](https://developers.google.com/tech-writing/one/audience).
Its advice to link to a fuller explanation at the point of need draws on
[the guidance on background material in how-to guides](https://diataxis.fr/how-to-guides/#key-principles).

In development, [Iterative Enhancement](skills/iterative-enhancement/SKILL.md)
extends a working skeleton as described in
[_Iterative Enhancement: A Practical Technique for Software Development_](https://www.cs.umd.edu/users/basili/publications/journals/J04.pdf).
To choose what to refine, we look across the user's activities before
detailing any one, following [Jeff Patton's story mapping practice](https://www.jpattonassociates.com/wp-content/uploads/2015/01/patton_story_mapping_bettersw_1109.pdf).
We size the pass around the feedback it can provide, as described in
[DORA's guidance on working in small batches](https://dora.dev/capabilities/working-in-small-batches/).

The skill leaves lower-level decisions open as the design takes shape,
drawing on [stepwise refinement](https://doi.org/10.1145/362575.362577).
It looks further ahead when a mistake would be hard to undo, applying
[George Fairbanks's risk-driven model](https://www.georgefairbanks.com/software-architecture/risk-driven-model/).
Revisiting the division of responsibilities when a later use exposes a
problem draws on his [Two Kinds of Iteration](https://www.georgefairbanks.com/ieee-software-v39-n1-jan-2022-two-kinds-of-iteration).

The skill examines a handoff from both sides, drawing on [Fowler's example
of an activity acting as a predecessor or a successor](https://martinfowler.com/bliki/RoleInterface.html).
Its question about what callers need to see draws on [WebAssembly's
validator and matcher](https://component-model.bytecodealliance.org/composing-and-distributing/composing.html#what-is-composition).
Connecting the validator's import to the matcher's export gives the
combined component a public validation interface while keeping matching
internal.

[Project Text Redundancy](skills/project-text-redundancy/SKILL.md) looks
for hand-maintained copies that would have to change with the same project
decision. This draws on [the discussion of duplicated knowledge in _The Pragmatic Programmer_](https://media.pragprog.com/titles/tpp20/dry.pdf#page=7).

[OpenAI's short index](https://openai.com/index/harness-engineering/#we-made-repository-knowledge-the-system-of-record)
points agents to design decisions. On the issue-resolution tasks in
[a study of repository context files, section 4.3](https://arxiv.org/html/2602.11988v3#S4.SS3),
providing context files did not meaningfully reduce the steps agents took
to reach a file touched by the reference patch. This profile treats
searching the source as part of the agent's job. A pointer earns its place
when it changes where the agent makes an edit. A one-off account of the
current architecture belongs in the task response.

## Synchronization

Run these commands from `profile/agent`.

The `agents` workspace synchronizes `skills/**` to `${HOME}/.agents`.

Preview and deploy the skills with these commands.

```bash
uv run contentctl --dry-run deploy agents
uv run contentctl deploy agents
```

To bring host edits back into the repository, run the adoption command.

```bash
uv run contentctl adopt agents
```
