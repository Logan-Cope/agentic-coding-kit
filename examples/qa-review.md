# qa-review: "All 13 pass" isn't done yet

**Real run.** The end of the same session as the [test-first example](test-first.md). Excerpts are trimmed; nothing is reworded.

## What it did

With every test green, most agents would report success here. Instead:

```
All 13 pass. Before I call it done, CLAUDE.md asks for **qa-review**:

Tests pass, and there's no linter or type-checker configured. Next I'll run the real
server and hit it the way a client would, and in parallel send the diff to a reviewer
with fresh context.
```

The reviewer got only the diff and the acceptance criteria, not the conversation that produced them. It came back with a defect the passing tests didn't cover:

> **1. Medium: the trusted-IP list grows forever** (violates "expired entries pruned; no unbounded growth")
> - **Where:** `src/rateLimit.js:182` (`const trusted = new Map()`) and `:229-230` (where `succeed()` adds the IP).
> - **Second effect:** the exemption never expires. A reassigned dynamic IP, or a shared NAT/CGNAT address one user once logged in from, skips that account's 100/24h block permanently.
> - **Fix:** store an expiry for each trusted IP (TTL around 30 days) [...] Also cap the number of trusted IPs per account.

The agent treated it as blocking and fixed it test-first:

```
The reviewer's first finding breaks the "no unbounded growth" criterion, so it blocks
done: the trusted-IP list grows forever and the exemptions never expire. I'll fix it
test-first.

RED: `size().trusted` doesn't exist yet. GREEN:
...
✔ trusted IPs expire after 30 days and are capped at 20 per account
```

Then the report opened with what you'd want to override, as the kit's `CLAUDE.md` asks:

> ## Things you may want to change
> 1. **Not committed, no branch.** Creating the `login-rate-limit` branch was declined, so the changes are uncommitted on `master`.
> 2. **I didn't start the real server.** Running `npm start` was declined. I tested the same exported `app` over real HTTP instead [...] To check it: `npm start`, then send 11 bad logins with curl.
> 3. **Trust from a past login now expires, which you didn't approve.** [...] trust lasts 30 days and each account keeps at most 20 IPs.

## What the skill forced

- **Green tests weren't the finish line.** A fresh-context review of the diff found a memory leak and a security hole (permanent exemptions) that 13 passing tests missed.
- **Critical findings blocked "done."** It fixed the defect instead of listing it as a follow-up.
- **Honest gaps, at the top.** It couldn't start the server in this run, so it said so first, with the exact command for you to check it yourself. It also flagged the 30-day decision it made without you.
