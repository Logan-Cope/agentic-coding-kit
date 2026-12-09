---
name: root-cause-debug
description: 'Use the MOMENT something is broken, failing, erroring, or behaving wrong (a failing test, a stack trace, "works locally but not in prod", flaky or intermittent behavior, unexpected output). Forces a 4-phase reproduce -> trace-root-cause -> fix-with-defense -> verify process, and forbids editing code before the actual cause is identified. Trigger on "fix this bug", "why is this failing", "this isn''t working", "debug", or any pasted error or stack trace. Do not start patching.'
---

# Root-Cause Debug

This skill is **rigid**: follow it, don't adapt the discipline away. Patching a symptom without understanding the cause breeds two more bugs downstream; an uninvestigated root cause doesn't disappear, it moves. When bugs appear, the tempting move is random fixes: change something, re-run, hope. That's gambling, not debugging, and it's the slow path dressed up as the fast one.

## The four phases (no code edits until Phase 3)

**Phase 1: Reproduce reliably.** A bug you can't reproduce, you can't confirm you've fixed. Get a deterministic repro first. If it's intermittent, making it reliable *is* the first investigation, and it usually exposes the cause (timing, ordering, shared state).

**Phase 2: Trace the root cause.** State a hypothesis explicitly: "I think X is the cause, because Y." Then prove it with evidence before touching code: add logging, inspect actual state and data, bisect the change history, follow the failure back to where it originates rather than where it surfaces. Cite what you found.

**Phase 3: Fix the cause, with defense-in-depth.** Fix the actual root cause, not the symptom. Then add a guard so this *class* of bug can't silently recur: a validation, an assertion, a type, a test that would have caught it. If you're swallowing an exception to make an error disappear without knowing why it threw, stop. That's a symptom patch.

**Phase 4: Verify under pressure.** Re-run the exact original repro and confirm it passes. Then run the broader test suite to confirm you didn't move the bug. For a former flaky bug, run it many times; passing once isn't proof.

## Two-strikes rule
If two distinct hypotheses both fail to pan out, STOP guessing on the same track and hand off to `get-unstuck` to change tactics (widen the search, question a load-bearing assumption, get a fresh-context look). Never keep firing fix attempts at the same idea; that thrash is where hours and tokens die.

## Escape hatch
If the user says "just try the quick fix," that's their call. Say plainly that it's a symptom patch with the cause still unknown, so it may resurface.
