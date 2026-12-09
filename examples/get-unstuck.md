# get-unstuck: a flaky CI test

**This one is illustrative, not a recorded run.** The other four examples are real sessions. Stalls are hard to stage on purpose, so this is a typical one written out, with the skill's actual rules doing the work.

## The task

> "The `checkout completes` e2e test fails about 1 run in 5 on CI. Make it pass reliably."

## Without the skill

The usual loop: bump a timeout from 5s to 10s. Rerun, green. Push, red on CI. Bump to 30s. Add a retry around the click. Add a `sleep(2000)` "for the animation." Each attempt is the same idea (it's slow, wait longer), the needle never moves, and an hour later the test is slower and still flaky.

## With the skill

`root-cause-debug` is already running. After two hypotheses fail, its two-strikes rule hands off to `get-unstuck`:

```
Two attempts on the same idea ("the page is slow, wait longer") and the failure
rate hasn't moved: still about 1 in 5. Switching tactics instead of a third timeout.

Different hypothesis: the test isn't slow, it's racing. Evidence to check:
- Does it fail more often when tests run in parallel?        -> ran 20x serial: 0 failures
                                                                 ran 20x parallel: 4 failures
- What's shared between parallel tests?                       -> every test logs in as
                                                                 demo@example.com and uses
                                                                 the same cart

Cause: two tests write to the same cart at once. The "slow page" was a cart that
another test had just emptied.

Fix: each test creates its own user and cart in a fixture. Removed the timeout bumps,
the retry and the sleep.

Verify: 50 runs in parallel, 0 failures. Test time went from 31s back to 6s.
```

## What the skill forced

- **It noticed the stall.** Two attempts at one idea with the failure rate frozen at 1 in 5 is thrash, not progress.
- **It changed the hypothesis, not the dose.** "Wait longer" became "something is shared," which is a different idea that could be tested in a minute.
- **It undid the junk.** The timeout bumps, retry and sleep came out, because they were patches on a cause that turned out to be something else.
- **It didn't quit.** The skill's default is to keep going. Escalating to you is only for real blockers: a decision it can't make, missing access, or several different approaches all failing.
