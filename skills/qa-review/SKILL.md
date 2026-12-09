---
name: qa-review
description: 'Use BEFORE declaring any coding work finished, ready, or done. After implementing a feature, fixing a bug, or finishing a task, and before saying "this is complete" or opening a PR. Forces objective checks (build, tests, types, lint) to actually run and pass first, then a fresh-eyes review of the diff against the plan''s acceptance criteria, blocking on critical findings. Trigger whenever implementation wraps up, or the user asks "is this done / ready", "review this", or "open a PR". Don''t rubber-stamp your own work.'
---

# QA Review

The context that wrote the code is biased toward believing it's correct; it just rationalized every decision into existence. "I think it's done" and "it's verified done" are different claims, and only the second one counts. This skill is the gate between them.

## The sequence

**1. Objective gate first: actually run it.** Run the build, the tests, the type-checker, the linter. Don't assume they pass because the code looks right. *Run them and read the output.* Anything red means not done; go back. No debating code quality on something that doesn't compile or fails its tests. If the diff changes UI (HTML, CSS, JSX/TSX, Svelte, Vue), also run `npx -y impeccable@4.13.2 detect <changed files or dir>` and fix the real hits (contrast, tiny text, missing viewport, skipped headings). Treat its taste calls, such as an "overused" font or side stripes the design chose on purpose, as advisory.

**2. Scope to the diff.** Review what actually changed, not the whole codebase.

**3. Judgment review against the acceptance criteria.** Pull the criteria from the plan and check the work against each one. Specifically look at: failure paths and edge cases (not just the happy path), error handling, anything security-sensitive, resource cleanup, and "works on my machine" assumptions (env, config, ordering, async timing).

**4. Fresh context for the review.** Where subagents exist, dispatch a reviewer with *only* the diff and the acceptance criteria, not the whole build conversation, so it isn't anchored by the author's reasoning. Where they don't (plain chat), do a deliberate re-read "as a reviewer who didn't write this," against the criteria.

**5. Block on critical, report specifics.** Critical findings (broken behavior, security holes, unmet criteria) block "done". Fix them; don't note them and move on. Report findings with concrete locations and concrete fixes, not "looks good" or vague worries. When it passes, state what you verified so "done" means something.

## Why this is non-negotiable
This is the verifier in the loop. Without it, an autonomous build will happily declare success on output that merely renders. With it, "done" is a checked claim, which is the whole point of being able to let a build run without watching every step.
