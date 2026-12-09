# Before you ship AI-written code

The mistakes agents actually make, and a fast way to check each one. Run the commands from your repo root, swap `main` for your base branch, and run `git add -N .` first so files the agent created show up in `git diff`. Tags like (A01) and (LLM10) point to the OWASP lists at the bottom.

## Correctness
- [ ] **You read the whole diff, and ran the checks yourself.** "All tests pass" in the agent's summary doesn't count.
  - Check: `git diff main --stat`, question every file outside the task, then run your test command and read the output.
- [ ] **Every library call exists in the version you have installed.** Agents invent methods, options and flags that look right.
  - Check: `npm ls <pkg>` or `pip show <pkg>`, then find each unfamiliar call in that version's docs. Or ask: "Link the doc for every new library call."
- [ ] **Tests check behavior, not the implementation.** A test that mocks the thing it tests, or asserts on internals, passes no matter what.
  - Check: break the logic on purpose (flip a `<`, return early). At least one test must go red.
- [ ] **No test was deleted, skipped or loosened to get green.**
  - Check: `git diff main -- '*test*' '*spec*' | grep -nE '^-.*(assert|expect)|\.skip|\.only|xit\(|pytest.mark.skip'`

## Security
- [ ] **No secrets in the code.** (A07, LLM02)
  - Check: `git diff main | grep -nEi '(api[_-]?key|secret|token|passw(or)?d)[^a-z0-9]{0,3}[:=]'`, or run a scanner such as gitleaks.
- [ ] **Every new endpoint checks who is calling and that they own the record, on the server.** (A01)
  - Check: call each new route with no token, then with a second user's token. Both must fail.
- [ ] **Every new package is real, the one you meant, and not brand new.** Agents suggest packages that don't exist, and attackers register those names. (A03)
  - Check: `npm view <pkg> time.created repository.url` (or the PyPI page), then `npm audit` / `pip-audit`.
- [ ] **No user input or model output is pasted into SQL, shell commands, HTML or file paths.** (A05, LLM05)
  - Check: `git diff main | grep -nE 'exec\(|eval\(|innerHTML|dangerouslySetInnerHTML|shell=True|f"(SELECT|INSERT|UPDATE|DELETE)'`
- [ ] **CI, Dockerfiles, package scripts and agent rules files changed only on purpose.** (A08)
  - Check: `git diff main --stat -- .github Dockerfile package.json CLAUDE.md AGENTS.md`

## Data
- [ ] **Every migration has a tested way back.**
  - Check: run up, down, up on a copy of production-shaped data. No down migration (a dropped column)? Take a backup and test the restore first.
- [ ] **Times are stored in UTC and converted only for display.**
  - Check: `git diff main | grep -nE 'new Date\(|datetime\.now\(\)|utcnow|toLocale'`, then ask: "What happens at 11 PM for a user in UTC-5, and on a daylight saving day?"
- [ ] **Money is never a float.**
  - Check: `git diff main | grep -nE 'parseFloat|toFixed|float\('` near money, and a test that `0.10 + 0.20` totals exactly `0.30`.
- [ ] **Writes are scoped and safe to repeat.**
  - Check: every `UPDATE` and `DELETE` has a `WHERE` you read yourself. Send the same create request twice in a test and get one row.

## Failure modes ("won't break on the weekend")
- [ ] **No silent catch blocks.** An empty catch turns an outage into missing data nobody notices. (A10)
  - Check: `git diff main | grep -nE 'catch *(\([^)]*\))? *\{ *\}|catch\(\(\) *=> *(\{ *\}|null)\)|except.*: *pass'`, then read every new catch: it logs, rethrows, or tells the caller.
- [ ] **Every loop, retry and network call has a limit.**
  - Check: `git diff main | grep -nE 'while *\(true\)|while True|retr(y|ies)|fetch\(|requests\.|axios'`. Each needs a timeout, a max attempt count and backoff. Python `requests` has no default timeout.
- [ ] **The app degrades when a dependency is down.**
  - Check: point the database or API URL at a closed port and use the feature. It should fail fast with a clear error, not hang.
- [ ] **You can roll back in minutes.**
  - Check: the rollback steps are written in the PR, and scheduled jobs are safe to run twice.

## Operability and cost
- [ ] **Every paid call has a cap: LLM, SMS, email, cloud APIs.** A retry loop around a paid call is an unbounded bill. (LLM10)
  - Check: `git diff main | grep -nE 'max_tokens|maxTokens'` shows a limit on every LLM call, there's a per-user rate limit, and a spend alert is set with the provider.
- [ ] **Errors reach a human, with context.** (A09)
  - Check: trigger one failure in staging and find it in your error tracker within a minute.
- [ ] **Missing config fails at startup.**
  - Check: start the app with one required env var unset. It should exit right away and name the variable.
- [ ] **A person owns this change.** The agent doesn't count.
  - Check: someone on the PR can explain every file in it.

---

**Sources**
- OWASP Top 10:2025: https://top10.owasp.org/2025/
- OWASP Top 10 for LLM Applications 2025: https://genai.owasp.org/llm-top-10/
- OWASP Secure Coding with AI Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html
- Speed at the Cost of Quality (the study from the video): https://arxiv.org/abs/2511.04427
