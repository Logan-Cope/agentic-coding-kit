# plan-first: "Add a rate limiter to the login endpoint."

**Real run.** A small Express API (login, notes, one test), Claude Code with Sonnet, kit installed with `./install.sh --project`. The same prompt was also run without the kit, from a clean config with no CLAUDE.md, skills or plugins. Excerpts are trimmed; nothing is reworded.

## Without the kit (21 seconds, $0.19)

The agent read three files and started writing. It created `src/rateLimit.js`, wired it in, replaced the test file with an updated version, ran the tests and reported:

> `POST /api/login` now allows 10 attempts per IP address every 15 minutes. After that it returns `429` with a `Retry-After` header until the window resets. Both tests pass, including a new one that checks the 11th attempt is blocked.

Then, after the code was already written, came the decisions it had made for you:

> **It limits per IP, not per account.** An attacker using many IPs could still try passwords against one email. [...] The trade-off is that someone could then lock a real user out of their account on purpose, which is why I left it out.

That's honestly decent code. But the limits, the per-IP-only choice and the lockout tradeoff were all decided silently and explained afterwards.

## With the kit (86 seconds, $0.41, no code written)

```
Using plan-first (per CLAUDE.md).
```

It measured a baseline before designing anything:

> **Now:** I sent 50 wrong-password logins and all 50 were checked; none were blocked. That's about 12.5 guesses a second from one client, with no ceiling.
> **To ship:** a committed test sends 50 wrong passwords **at the same time**. Exactly 10 should get a normal "wrong password" response (401) and 40 should be refused as rate-limited (429).

It wrote a plan, then sent it to a reviewer with no conversation history. The reviewer found problems in the agent's own plan before any code existed:

> - Parallel requests got past the limit.
> - A successful login refilled the attacker's budget.
> - Memory could grow without limit from made-up emails.
> - A non-string email crashed the endpoint.
> - Tests would have shared counters and interfered with each other.
> - IPv6 could get around the per-IP limit.
> - The before/after measurement was a throwaway script; it's now a committed test.

Then it stopped and asked, with a recommendation:

> **How hard should the account limit lock out a victim?** An account is blocked after 100 failed logins in 24 hours. An attacker can use that to lock someone out by sending 100 bad guesses from any IPs.
> - **(b) Recommended:** an IP that has successfully logged into that account before is exempt from the account block. Real users on a known device are never locked out, for about 10 more lines.
>
> Reply **go** with your choice on question 1 (or just "go" for option b), and I'll build it test-first.

## What the skill forced

- **Decisions before code.** The lockout tradeoff, the limits and the proxy assumption came to you as questions before any code existed.
- **A number to beat.** "All 50 guesses get through" became a test that has to show 10 through and 40 blocked, even under concurrent load.
- **A second pair of eyes on the plan.** Seven problems got fixed in a markdown file instead of in code.
- **The cost.** Four times slower and twice the price for this step. For a login endpoint, that's a trade I'll take every time. For a typo fix, the skill scales down to a few sentences.

What happened after "go": [test-first](test-first.md) and [qa-review](qa-review.md).
