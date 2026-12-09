# test-first: building the approved rate limiter

**Real run.** The same session as the [plan-first example](plan-first.md), resumed with: "Go with (b). No reverse proxy. Limits are fine." Excerpts are trimmed and my notes are in parentheses; nothing is reworded.

## What it did

```
Using test-first for the build.

RED: unit tests for the limiter first.
$ node --test test/rateLimit.test.js
Error [ERR_MODULE_NOT_FOUND]: Cannot find module '.../src/rateLimit.js' imported from '.../test/rateLimit.test.js'

RED, and it failed for the expected reason: the module doesn't exist yet. Now GREEN:
  (writes src/rateLimit.js)
$ node --test test/rateLimit.test.js
✔ blocks an IP after 10 failures and unblocks after the window
✔ IPv6 addresses in the same /64 share a bucket; IPv4-mapped is IPv4
✔ blocks an account after 100 failures from 100 IPs; other accounts unaffected
...
Unit tests pass (7/7). RED next for the HTTP tests:
$ node --test test/login.test.js
SyntaxError: The requested module '../src/server.js' does not provide an export named 'createApp'

RED, as expected (`createApp` doesn't exist yet). Now wire it into the server:
$ npm test
✔ login rejects a bad password
✔ a few typos then the right password logs in and the token works
✔ 11th failed attempt gets 429 with Retry-After, even with the right password
✔ eval vs baseline: 50 concurrent guesses -> only 10 evaluated
...
All 13 pass.
```

The plan's measurement became a committed test, and the throwaway baseline script now reports:

```
{ '401': 10, '429': 40 }      (before the change: { '401': 50 })
```

## What the skill forced

- **Every test failed first, for the right reason.** A missing module and a missing export, not some unrelated error. A test that passes before the code exists isn't testing anything.
- **Tests for behavior, not internals.** "A few typos then the right password still works" and "50 guesses at once, only 10 evaluated" are things a user or attacker would notice. Nothing in the suite mocks the limiter it's testing.
- **A fake clock instead of waiting.** The 15-minute and 24-hour windows are tested in milliseconds, so the suite stays fast enough to run on every change.
- **The edge cases from the plan review became tests:** IPv6 /64 bucketing, parallel requests, and success not refilling the budget.
