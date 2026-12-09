---
name: test-first
description: 'Use when implementing any code that will be maintained (features, functions, modules, bug fixes that should stay fixed). Enforces literal RED-GREEN-REFACTOR: write the failing test first, watch it fail, write minimal code to pass, watch it pass, then refactor. Trigger on "implement", "write the function", "add this feature", "build this", or any coding task on code that matters, and whenever the user mentions "TDD" or "tests". Code written before its test is suspect.'
---

# Test First

A test written *after* the code mostly confirms the code does what it already does, bugs and all. A test written *first* defines the behavior you actually want, and proves the code meets it. The discipline is what keeps "I'll add tests later" from becoming "there are no tests." Beyond correctness, every passing test is a verifier the agent can self-correct against, which is what lets a build run autonomously without drifting.

This skill is **rigid**: follow the cycle exactly. Code written before its test gets deleted and redone. That's not punishment; it's the only way the test means anything.

## RED, GREEN, REFACTOR, per behavior

**RED: write the failing test first.** Write a test for the specific behavior you're about to build. Then *run it and watch it fail* with the expected failure (e.g. "function not defined"), not some unrelated error. If it passes before you've written code, the test is wrong: it's not testing what you think.

**GREEN: minimal code to pass.** Write the least code that makes the test pass. Not the elegant general version yet, just the simplest thing that goes green. Run it and watch it pass. Resist building beyond what the test demands (YAGNI).

**REFACTOR: clean it up, tests still green.** Now improve the code (names, structure, dedupe), re-running the test after each change to confirm it stays green. Refactor only with a passing test as your safety net.

**Commit** the test and implementation together, then move to the next behavior.

## What makes a good test
Test behavior and outcomes, not implementation details (so refactoring doesn't break the test). Cover the failure paths and edge cases, not just the happy path. One clear thing per test.

## When to skip, and the tradeoff
For a genuine throwaway spike or one-off script you'll delete, full TDD can be overkill. Say so and proceed without it, but flag that the code is then unverified and shouldn't graduate into anything maintained without tests. For anything that will live, default to test-first. If the user explicitly says skip tests, follow that, but name the tradeoff in one line.
