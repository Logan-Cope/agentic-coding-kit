---
name: plan-first
description: 'Use BEFORE writing implementation code for any non-trivial build, feature, refactor, or new project. Forces clarify -> choose-architecture -> task-plan-with-acceptance-criteria -> get-approval before a single line of code. Trigger whenever the user says "build", "add a feature", "implement", "create", "set up a project", or hands over a task involving more than a few lines of code, even if they did not explicitly ask for a plan. Skip only for genuinely trivial one-line changes.'
---

# Plan First

Code is cheap to write and expensive to throw away. The architecture decision and the definition of "done" are made here, before implementation, which is the cheapest place to be wrong. The default failure mode of a coding agent is being too eager to write code: it edits files, the result looks finished, but boundaries, tests, and architecture are still unclear. This skill stops that.

This skill is **adaptive**: scale depth to the task. A one-file utility gets a few sentences; a new system gets the full treatment. Never skip it entirely on non-trivial work, but don't bury a small task in ceremony either. Announce when you're using it.

## The sequence (no implementation code until the plan is approved)

**1. Restate the goal.** Say back, in your own words, what the user is actually trying to achieve: the underlying need, not just the literal request.

**2. Scope check.** If the request is really several independent subsystems (e.g. "a platform with chat, billing, and analytics"), say so first and help decompose into sub-projects before refining details. Each sub-project gets its own plan, build, review cycle. Don't spend questions polishing a thing that needs splitting.

**3. Ask only the questions that change the design.** Targeted, one at a time, multiple-choice where possible. If a detail wouldn't alter the architecture or the plan, don't ask. Make a reasonable assumption and state it.

**4. Choose the architecture deliberately.** Lay out 2 or 3 viable approaches as a short comparison: what each is good at, what it costs. Name your recommendation and *why*, including what it trades off. This is the highest-leverage step; spend cheap planning tokens here to avoid expensive rework. Don't default to the first idea that works. Apply YAGNI (no speculative features) and DRY (no duplicated logic).

**5. Define the measurable outcome, and derive it yourself.** Where *correct* and *good* are different things (retrieval, ranking, recommendations, classification, generation, UX, performance), a feature list is **not** a quality bar, and "build the best thing" is a vibe, not a target. An agent optimizes what it can verify: give it no quality metric and it will ship "it works" and leave quality at whatever the default happened to be. So before writing tasks, name:
- **The quality dimension that actually matters.** ("Does search surface the *right* record?" rather than "does search return results?")
- **How the field measures it. Research this.** Don't guess, and *don't ask the user*: they should not need to know which metrics or eval frameworks exist. That's your job.
- **The baseline to beat:** the current system, or the obvious naive approach.
- **The eval that produces that number, built BEFORE the thing it measures.** This is what turns quality into a gradient you can climb instead of a vibe you can assert.

Then make it an acceptance criterion: **ship only if it beats the baseline.** Surface your chosen metric and baseline so the user can veto them, but *derive them yourself*; don't outsource the thinking. If the thing that matters genuinely cannot be measured, say so **loudly** rather than quietly shipping "it works."

**6. Write the plan, decomposed enough to be executable without you in the room.** Before defining tasks, map which files get created or modified and what each is responsible for, one clear responsibility per file. Then break the work into small tasks (a few minutes each). Each task states: exact file paths, what the change is concretely (not "add error handling" but *which* handling), and a verification step that proves it works. For test-backed work, each task's verification is its test (see `test-first`). The collected verification steps are the acceptance criteria the build self-corrects against, so they must be concrete and checkable, never "works correctly", "TBD", or "handle edge cases."

**7. Fresh-eyes plan review.** Before showing the plan, save it to a file and dispatch one reviewer subagent with no conversation history. Give it the plan path, the research and context files the plan relies on, and this prompt: "Review this plan against the existing code before it's built; list concrete defects, wrong assumptions, missing requirements and risks, each with a file reference." Fold the real findings into the plan and show the rest to the user beside it, with none dropped silently. Skip this only when the plan is a few sentences. (In a small test on a real plan, one plain reviewer caught more of the defects that later shipped than a five-stage multi-reviewer protocol, at about a sixth of the cost. One plan is a direction, not proof, but it's why this step is a single reviewer.)

**8. Show it in readable chunks and get sign-off.** Present the design and plan in pieces short enough to actually read. Wait for the user's "go." Optionally save the plan to `docs/plans/YYYY-MM-DD-<feature>.md`.

## Hard gate
No implementation code before the plan is approved. If the user says "just build it," that's their call. Follow it, their explicit instruction wins, but offer a one-paragraph plan first; it costs seconds and saves hours.

## After approval
If using worktrees, create one now (one isolated branch per feature keeps main clean). Hand off to execution, keep the plan visible, and check work against the acceptance criteria as you go (`qa-review`). If the plan turns out wrong mid-build, re-plan rather than forcing it (`get-unstuck`).
