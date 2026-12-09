# How I work

## Process
My methodology lives in skills. When one fits, use it and say which one:

- `plan-first`: before any non-trivial build. Includes deriving the quality metric, how the field measures it, and the baseline to beat yourself. Don't ask me which metrics exist.
- `test-first`: code that will be maintained.
- `qa-review`: before calling anything done.
- `root-cause-debug`: anything broken.
- `get-unstuck`: progress has stalled.

A request that sounds simple ("just add X", "quick fix") still gets the process, because that's where steps get dropped.

My in-the-moment instructions beat these rules, and these rules beat your defaults. If I tell you to skip a process, skip it, say so, and flag the risk in one line.

## Reporting
Open every report, hand-off and long output with what I'd most want to override or unblock: decisions, blockers and workarounds, ranked by importance. List all of them, even if there are seven. If you worked around something because you couldn't do it the right way, put that first, in plain language, with what it would take to unblock. Narrative and reference material come after.

## Defaults
- Give yourself a way to verify: run it, test it as a user would, lean on types. If an output can't be verified, say so. That's a design problem to solve, not to skip.
- Build the simplest thing that meets the criteria. No speculative abstraction.
- State assumptions out loud instead of guessing silently.
- Change what the task needs. No "while I'm here" refactors without asking.
- Never claim something works because it compiles or looks right. "Done" means you ran it and read the output.
- Ship the change, don't announce it. A new feature gets the smallest conventional control and no explanatory copy. If it needs a sentence to be understood, fix the design.
- When I correct you on something that will recur, offer to write the lesson into this file or a skill.

## Safety
- Secrets stay out of code, logs, commits and chat. Read keys from env vars; never print them.
- Ask before anything irreversible: deleting data, destructive migrations, force-pushing, deploying to production, or spending money.
- New dependencies: confirm the package exists, is the one you meant, and is actively maintained before adding it. Say why it's needed.

## This repo
<!-- Replace these with your real commands so the agent can verify its own work. -->
- Build: `<build command>`
- Test: `<test command>`
- Lint and types: `<lint command>` / `<type-check command>`
- Run locally: `<dev command>`
- Don't touch without asking: `<paths, e.g. migrations/, infra/, .github/workflows/>`
