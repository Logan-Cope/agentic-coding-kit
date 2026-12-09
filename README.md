# The "eyes open" agentic coding kit

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <img src="assets/hero-light.png" alt="The “eyes open” agentic coding kit: Claude Code that plans before it codes and proves its work before it says done. CLAUDE.md routes to five skills: plan-first, test-first and qa-review in order, then root-cause-debug and get-unstuck for when it breaks or stalls.">
</picture>

Five skills, a `CLAUDE.md` and a one-page ship checklist that make Claude Code plan before it codes, prove its work before it says "done," and tell you what it decided for you. It's the setup I use every day, cleaned up so you can drop it into your own work.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/how-it-works-dark.png">
  <img src="assets/how-it-works-light.png" alt="How it works. CLAUDE.md points each moment at a skill. The main loop runs plan-first (before any code), then test-first (red, then green), then qa-review (before done), and a review finding sends the work back to test-first. When something breaks: root-cause-debug. When it stalls: get-unstuck.">
</picture>

## 60-second quick start

```bash
git clone https://github.com/Logan-Cope/agentic-coding-kit.git && cd agentic-coding-kit
./install.sh             # every project: ~/.claude/skills and ~/.claude/CLAUDE.md
```

Or, from the root of one repo: `path/to/kit/install.sh --project`. It never overwrites anything without asking.

Then open Claude Code in a real project and ask for something non-trivial, like:

> Add a rate limiter to the login endpoint.

Here's what that exact prompt did on a small Express API, once without the kit and once with it. Same repo, same model (Sonnet), real runs. "Without" means a clean config: no CLAUDE.md, skills or plugins.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/before-after-dark.png">
  <img src="assets/before-after-light.png" alt="Same prompt, same repo, same model. Without the kit: 0 decisions put to you before code, no plan to review, no review of the diff, 21 s and $0.19 to first answer. With the kit: 4 decisions put to you before code, 7 problems found in its own plan, 1 memory leak that 13 passing tests missed, 86 s and $0.41 to first answer.">
</picture>

| | Without the kit | With the kit |
|---|---|---|
| First move | Read 3 files and started writing code | `Using plan-first (per CLAUDE.md).` Measured a baseline: 50 of 50 wrong-password guesses got through |
| Decisions (limits, per-IP vs per-account, lockout risk) | Made silently, explained after the code was written | 4 questions with a recommendation, before any code |
| Review | None | A fresh reviewer found 7 problems in the agent's own plan, including parallel requests slipping past the limit |
| After "go" | Nothing to approve: the code was already written | Every test written and watched failing first. Then a fresh review of the diff found a memory leak 13 passing tests missed, and it fixed it |
| Time and cost to first answer | 21 s, $0.19 | 86 s, $0.41 |

The kit's version opened its answer like this (markdown formatting stripped):

```
The plan is written and reviewed. I'm waiting for your go before writing any code.

## Decisions for you
1. How hard should the account limit lock out a victim? An account is blocked after
   100 failed logins in 24 hours. An attacker can use that to lock someone out by
   sending 100 bad guesses from any IPs.
   - (b) Recommended: an IP that has successfully logged into that account before is
     exempt from the account block. Real users on a known device are never locked
     out, for about 10 more lines.
```

It's slower and costs more per step. That's the point: you trade a minute for decisions you can see. Full transcripts are in [`examples/`](examples/).

## Who it's for

Working software engineers using Claude Code on code that has to keep running after the demo. If you're the one who ends up owning what the agent wrote, this is for you.

## What's inside

| File | What it does |
|---|---|
| `CLAUDE.md` | Standing instructions. Tells the agent which skill fits which moment, how to report back, and what "done" means. |
| `skills/plan-first` | Plan before code: restate the goal, compare 2 or 3 approaches, define what "good" means and how to measure it, get a fresh reviewer on the plan, then wait for your go. |
| `skills/test-first` | Red, green, refactor. Write the failing test, watch it fail, then make it pass. |
| `skills/qa-review` | Before "done": actually run build, tests, types and lint, then review the diff with fresh context against the plan. |
| `skills/root-cause-debug` | When something breaks: reproduce it, prove the cause, fix the cause plus a guard, verify. No patching before the cause is known. |
| `skills/get-unstuck` | When the agent is going in circles: switch to a different idea instead of trying the same fix a third time. |
| `ship-checklist.md` / [`.pdf`](ship-checklist.pdf) / [`.png`](assets/ship-checklist.png) | One page: "Before you ship AI-written code." The mistakes agents actually make, each with a command or question to check it. |
| `repo-map.md` / [poster](assets/repo-map.pdf) | Twelve tools I use or have tested, and when to reach for each. |
| `examples/` | One worked example per skill. Four are real recorded runs. |
| `install.sh` | The installer. |

## Install details

```bash
./install.sh              # user-wide: ~/.claude/skills/ and ~/.claude/CLAUDE.md
./install.sh --project    # this repo only: ./.claude/skills/ and ./CLAUDE.md (run from your repo root)
```

What it does, every time:

- Copies each skill folder. If you already have a skill with the same name and it's different, it asks before replacing it, and moves your old copy to `skills-backup/` next to the skills folder (outside it, so Claude doesn't load two versions).
- Copies `CLAUDE.md` if you don't have one. If you do, it asks before appending the kit's instructions to the end. It never replaces your file.
- With no terminal to ask on (CI, a pipe), it skips anything that exists and tells you.
- Prints what it installed, replaced and skipped. Running it twice is safe.

Then fill in the **This repo** section at the bottom of `CLAUDE.md` with your real build, test and lint commands. That part matters more than it looks. An agent that knows how to run your tests can check its own work. One that doesn't will guess.

To check it worked, start Claude Code and type `/skills`. You should see all five.

Prefer to do it by hand? Copy `skills/*` into `~/.claude/skills/` (or `.claude/skills/` in a repo) and merge `CLAUDE.md` into yours. That's all the script does.

## How the pieces work together

`CLAUDE.md` is the router. It tells the agent which skill fits which moment, so you don't have to remember to ask:

1. **Building something?** `plan-first` runs before any code. The plan ends with checkable acceptance criteria.
2. **Writing the code?** `test-first` turns each criterion into a test that has to fail first and then pass.
3. **Think it's done?** `qa-review` runs everything for real and reviews the diff with fresh context. "Done" becomes a checked claim.
4. **About to ship?** That's you, with the ship checklist. The skills catch a lot. They don't own the code. You do.
5. **Something broke?** `root-cause-debug`. **Going in circles?** `get-unstuck`.

`repo-map.md` is for going further: browser testing, AI review in CI, scanning skills before you install them.

## How to adapt this

**Make `CLAUDE.md` yours.** Fill in "This repo" first. Then add the rules you keep repeating in chat: your framework's conventions, "use pnpm, not npm," "migrations go through Alembic," the folders it should never touch. When the agent gets something wrong twice, that's a line for this file. The last rule in Defaults asks the agent to offer exactly that.

**Turn a skill off when it costs more than it saves:**

- `test-first` on spikes, prototypes and one-off scripts you'll delete. Just say "skip tests, it's a spike." The `CLAUDE.md` tells the agent to comply and flag the risk in one line.
- `plan-first` on small, obvious changes. It already scales down to a few sentences, but if it still feels heavy for a repo, remove its line from `CLAUDE.md`.
- `qa-review`'s UI step (`npx impeccable detect`) if you don't ship front-end code. Delete that sentence from the skill.

To keep a skill but only run it when you ask, add `disable-model-invocation: true` to its frontmatter. It then runs only when you type `/plan-first` (or whichever). To remove one completely, delete its folder from your skills directory.

I'd keep `qa-review` and `root-cause-debug` on everywhere. They're the two that stop "looks done" from shipping.

**Using a different agent?** The skills are plain markdown. Paste the one you need into whatever rules file your tool reads (for example `AGENTS.md`).

## What I changed from my own setup

These are copies of the skills I run every day. To make them shareable I:

- Took out everything tied to my own workspace, plus references to two skills that run work across parallel agents (they depend on the rest of my setup, so they're not included).
- Rewrote the note on step 7 of `plan-first`. It was a dated entry from my own test. Now it's the plain finding: one fresh reviewer on the plan beat a multi-stage review protocol in my test, at a fraction of the cost.
- Cleaned up punctuation. The substance of every skill is unchanged.

The `CLAUDE.md` is based on my real global instructions with the personal parts removed. I added "Safety" (secrets, irreversible actions, new dependencies), one line on what "done" means, and the "This repo" section.

## The study from the video

Researchers at Carnegie Mellon looked at 806 open-source projects that adopted Cursor. Output jumped for a month or two, while static analysis warnings and code complexity kept climbing. [Speed at the Cost of Quality (arXiv)](https://arxiv.org/abs/2511.04427)

That's the whole point of this kit. Keep the speed. Watch the cost.

## Credits

These skills are my own versions, written for how I work. They build on ideas popularized by Jesse Vincent's [superpowers](https://github.com/obra/superpowers) (MIT): plan before code, the red-green-refactor gate, four-phase root-cause debugging, and fresh-context reviewers. Those in turn rest on long-standing practices like test-driven development.

The checklist's security items draw on OWASP's [Top 10:2025](https://top10.owasp.org/2025/), [Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) and [Secure Coding with AI Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html).

## License

MIT. See [LICENSE](LICENSE). Use it, fork it, change it for your team.

---

Built by Logan Cope / Kings Flow ([kingsflow.co](https://kingsflow.co)). YouTube: [@logancope21](https://www.youtube.com/@logancope21)
<!-- Optional: add the newsletter link here before publishing. -->
