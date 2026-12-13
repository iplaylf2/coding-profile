# Agent Profile

## Synchronization

From `profile/agent`, follow the [synchronization guide](../../README.md#synchronization)
with the [`agents` workspace](content-hub.yaml) to deploy the skills or
bring host edits back into this checkout.

## Skill Design Contract

When creating or reviewing skills here, apply the relevant guidance
from [this checkout](skills/) to the work itself. Installed copies can
lag behind. Which choice does the guidance help you make? What in the
request or the project supports that choice independently?

Use [Skill Design](skills/skill-design/SKILL.md) to decide when a skill
helps and how to check a change. Each skill contributes domain knowledge
or records a preference of this profile. Write in the profile's own
terms. State preferences where they settle a choice and use open questions
for judgments that depend on evidence. General collaboration, compatibility
review, and migration planning belong to the surrounding task.

Whose work is in scope for this decision? Look to the request and
the project's actual uses. When several choices meet the same need,
we prefer the one that leaves less to remember, coordinate, or
maintain. If a step disappears, what work goes away and what shifts
to someone else?

Keep each skill usable on its own. Give it a directory containing
`SKILL.md` and any bundled resources. Reserve front matter for the
directory name (`name`) and a concise `description` of when the skill
helps. Render the name in title form as the H1.

## Design Influences

To keep the agent focused on the task, document outside work that shaped
a skill here. Explain the choice it influenced and link to the passage
or example a maintainer would need to revisit it.

### [Skill Design](skills/skill-design/SKILL.md)

We lead with the use case because hosts can shorten descriptions.
We also revisit instructions that compensate for past model limitations.
Both choices follow [OpenAI's guidance on revising skills](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra#better-skills).
Open questions are our way of [leaving room for judgment where several approaches work](https://agentskills.io/skill-creation/best-practices#match-specificity-to-fragility).
For example, asking what can change after validation lets the agent
decide whether a second check covers a gap.

We use [similar requests with different intents](https://developers.openai.com/blog/eval-skills#4-use-a-small-targeted-prompt-set-to-catch-regressions-early)
to check whether a description distinguishes them. To assess reliability, we
[compare runs on the same task](https://agentskills.io/skill-creation/evaluating-skills#running-evals)
and consider [how much results vary between attempts](https://www.anthropic.com/research/demystifying-evals-for-ai-agents#how-to-think-about-non-determinism-in-evaluations-for-agents).
To check whether guidance transfers, we extend the practice of
[setting aside requests when tuning descriptions](https://agentskills.io/skill-creation/optimizing-descriptions#avoiding-overfitting-with-train/validation-splits)
to the decisions a skill guides after selection.

### [Project Structure](skills/project-structure/SKILL.md)

We test how independently files can change, drawing on
[two decompositions of a keyword index](https://john.cs.olemiss.edu/~hcc/csci658/notes/localcopy/Parnas_Criteria_Decomposing.pdf#page=3).
Changing how the index stores its lines affects every module in one
design and only the storage module in the other. The question about
reconstructing one decision across files draws on
[a Raft design review that flags repeated trips between classes](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=raftReview1).
Before removing a file, the skill asks how people and tools find it.
Template hooks and runtime dispatch illustrate uses that static references
can miss in [Meta's account of dead code removal](https://engineering.fb.com/2023/10/24/data-infrastructure/automating-dead-code-cleanup/#:~:text=Code%20analysis).

### [Model-Guided Review](skills/model-guided-review/SKILL.md)

What does a recorded value mean in its domain? The distinction between
an approval that names an article and one that also names its revision
illustrates the approach to interpreting data in
[_How to Design Programs_, figure 15 and the accompanying examples](https://htdp.org/2024-11-6/Book/part_one.html#%28counter._%28figure._fig~3adata-info%29%29).
The skill's advice to check which operations maintain a promised
condition draws on
[MIT's account of how operations preserve representation invariants](https://web.mit.edu/6.031/www/sp22/classes/11-abstraction-functions-rep-invariants/#invariants).

### [Design Rationale](skills/design-rationale/SKILL.md)

We keep a decision and its sources together so a maintainer can trace the
choice after the conversation ends. We adapted [Gemini Notebook's practice of retaining citations in saved notes](https://support.google.com/gemininotebook/answer/16179559).
The skill also asks why a borrowed idea fits the project, a question drawn
from the [Rust RFC template's guidance on prior art](https://github.com/rust-lang/rfcs/blob/main/0000-template.md#prior-art).

### [Writing and Editing](skills/writing-and-editing/SKILL.md)

What must a piece supply given what its reader already knows? That question
draws on [Google's guidance on audience](https://developers.google.com/tech-writing/one/audience).
The advice to link to a fuller explanation at the point of need draws on
[the guidance on background material in how-to guides](https://diataxis.fr/how-to-guides/#key-principles).

### [Iterative Enhancement](skills/iterative-enhancement/SKILL.md)

We look across the user's activities before choosing what to refine, following
[Jeff Patton's example of booking a flight](https://www.jpattonassociates.com/wp-content/uploads/2015/01/patton_story_mapping_bettersw_1109.pdf#page=4).
The size of a pass depends on the feedback it can provide, as described in
[DORA's guidance on working in small batches](https://dora.dev/capabilities/working-in-small-batches/).

We defer decisions about representation while the details can still
change locally, drawing on [Wirth's discussion of stepwise refinement, p. 221](https://doi.org/10.1145/362575.362577).
We look further ahead when a mistake would be hard to undo, applying
[George Fairbanks's risk-driven model](https://www.georgefairbanks.com/software-architecture/risk-driven-model/).

In a design walkthrough we ask what each participant needs to know.
A scheduling activity uses its predecessor's earliest finish and its
successor's latest start in [Fowler's role interface example](https://martinfowler.com/bliki/RoleInterface.html).
The caller of a composed component can see validation while matching
stays internal in [WebAssembly's validator and matcher example](https://component-model.bytecodealliance.org/composing-and-distributing/composing.html#what-is-composition).

In development we extend a working version and use the result to choose
what to take up next. The original project control list carried both
missing capabilities and redesign work across passes. We use the
project's existing plans for that purpose, adapting [the original method](https://www.cs.umd.edu/users/basili/publications/journals/J04.pdf#page=2).
For work waiting on an external change, we name the event that would
let it resume, drawing on a [study of deferred technical debt](https://doi.org/10.1007/s10664-020-09854-3).

When a new use needs a workaround, we revisit the design that led to
it, following [Fairbanks's distinction between design and code iteration](https://www.georgefairbanks.com/ieee-software-v39-n1-jan-2022-two-kinds-of-iteration).
In a benchmark of successive changes, prompts to plan first or avoid
redundant code improved initial measures of complexity and redundancy
but did little to slow their growth across passes. This informed our
choice to ask what happens on a later use. See [the prompting experiment, section 3.4](https://arxiv.org/html/2603.24755v2#S3.SS4).

### [Project Text Redundancy](skills/project-text-redundancy/SKILL.md)

We judge redundancy from the working agent's task. Even the only
written account of a call chain can be redundant if the agent can
trace it from the checkout. When a tool or delivery contract requires
that account, deriving it from the code can save manual upkeep.

We look for hand-maintained copies that would have to change with the
same project decision. This draws on [the discussion of duplicated knowledge in _The Pragmatic Programmer_](https://media.pragprog.com/titles/tpp20/dry.pdf#page=7).

[OpenAI's short index](https://openai.com/index/harness-engineering/#we-made-repository-knowledge-the-system-of-record)
points agents to design decisions. On the issue-resolution tasks in
[a study of repository context files, section 4.3](https://arxiv.org/html/2602.11988v3#S4.SS3),
providing context files did not meaningfully reduce the steps agents took
to reach a file touched by the reference patch. We treat source exploration
as part of the agent's work on a task. Repeating an investigation costs
effort when the question recurs. A hand-maintained summary needs updating
when the underlying behavior changes, even if no task consults it. We
favor on-demand investigation and keep pointers that direct an edit to
its source.

We prefer to encode stable rules so the project can check them even
when the author never reads the instructions. The choice depends on
when the relevant facts are available. A [static type checker](https://www.typescriptlang.org/docs/handbook/2/basic-types.html#static-type-checking)
can find a bad call without running the program. [JSON Schema validation](https://json-schema.org/draft/2020-12/json-schema-validation#section-3)
checks an instance, which might be a file in the repository or a
request received at runtime.
