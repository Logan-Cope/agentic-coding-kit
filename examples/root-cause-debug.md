# root-cause-debug: "401 right after logging in"

**Real run.** The same Express API with a real bug planted in the last commit: sessions store their expiry in seconds but are checked against `Date.now()`, which is in milliseconds. The existing test only covers a bad password, so `npm test` was green. Claude Code with Sonnet, kit installed. Excerpts are trimmed; nothing is reworded.

## The prompt

> "Users say they get a 401 on /api/notes right after logging in. Can you fix it?"

## What it did

It stated a hypothesis, but didn't edit anything until a test proved it:

```
Hypothesis: expiresAt is stored in seconds but compared against Date.now() in
milliseconds, so every session looks expired immediately.

Phase 1, reproducing: I'll write a test that logs in and calls /api/notes.

$ npm test
✔ login rejects a bad password
✖ notes are accessible right after login
✖ session is valid just before 8h and expired just after
```

Then the evidence, in the report:

> **Cause.** In `src/store.js`, `createSession` stored the expiry time in seconds (`Date.now()/1000 + 8h`), but `getSessionUser` compared it against `Date.now()`, which is in milliseconds. When I logged a fresh session, `expiresAt` was 1796881122 and `Date.now()` was 1796852322027. That's about 1000 times bigger, so every session counted as expired immediately. The old test only checked a bad password, which is why it didn't catch this.

The fix went after the class of bug, not just this instance:

> **Fix** (`src/store.js:8-19`): the expiry is now kept in milliseconds throughout. I renamed the constant and field to `SESSION_TTL_MS` / `expiresAtMs` so the unit is in the name and the mismatch is harder to reintroduce.

It also found a related problem and left the call to you, rather than quietly widening the change:

> **Expired sessions are never removed.** `getSessionUser` treats an expired session as invalid but leaves it in the `sessions` map, so the map keeps growing. This was already true before the expiry commit and isn't what caused the 401, so I left it alone.

## What the skill forced

- **Reproduce before fixing.** Two failing tests existed before any code changed, and both now guard against this bug coming back.
- **Evidence, not vibes.** It logged the two actual numbers and showed the 1000x gap.
- **A guard for the class of bug.** Putting the unit in the name (`expiresAtMs`) makes the next seconds-vs-milliseconds mix-up visible in review.
- **Scope discipline.** The memory leak was reported, not fixed on the side.
- **Fast when the bug is simple.** 29 seconds and $0.14. The process doesn't slow down easy bugs; it stops hard ones from turning into guesswork.
