# Repo map

Twelve things I actually use or have tested for agentic coding, and when I'd reach for each. Nothing here is on the list because it's popular. Every link was checked in December 2026.

**Official** = made by Anthropic. **Vendor** = made by the company behind the tool. **Community** = an individual or open-source project.

| Tool | Who | Reach for it when |
|---|---|---|
| [Claude Code](https://github.com/anthropics/claude-code) | Official | You want the agent itself. It's what I build with every day, and skills, hooks, subagents and CLAUDE.md are where the rest of this kit plugs in. |
| [Claude plugins directory](https://github.com/anthropics/claude-plugins-official) | Official | You want vetted add-ons. I keep three on: `security-guidance` (flags injection, XSS, hard-coded secrets and more as the agent edits and before it commits), `feature-dev` (explore, architect and review agents) and `playwright`. |
| [anthropics/skills](https://github.com/anthropics/skills) | Official | You've explained the same workflow to the agent twice. `skill-creator` turns it into a skill and tests that it triggers. |
| [Claude Code GitHub Action](https://github.com/anthropics/claude-code-action) | Official | You want the agent in CI: reviewing PRs or turning an issue into a PR. Pin it to a commit SHA and give it the smallest token you can. |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Vendor | The agent should test like a user. It drives a real browser, clicks through what it built and sees what actually rendered. |
| [SkillSpector](https://github.com/NVIDIA/SkillSpector) | Vendor | Before you install someone else's skill, plugin or MCP server. Treat the output as a list of lines to read, not a verdict: in my scans, every critical hit turned out to be a false positive on review. |
| [Vercel agent skills](https://github.com/vercel-labs/agent-skills) (`web-design-guidelines`) | Vendor | Right before shipping UI. It reviews against a written rule set: accessibility, focus states, forms, loading states. |
| [Impeccable](https://github.com/pbakaus/impeccable) | Community | You want a fast, deterministic check for UI problems. I only use its detector (`npx impeccable detect`), which is a step in `qa-review`. The full plugin's hooks fired on every edit, so I took it out. |
| [Unslop](https://github.com/heydamir/unslop) | Community | A vibe-coded UI looks AI-generated (purple gradients, glows, emoji labels). It rebuilds the screen around a direction taken from the product. It won my blind side-by-side against the alternatives. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Community | The agent keeps writing more code than the problem needs. Rules for "the laziest senior dev in the room." Still testing it. Turn it on per project, not globally, because it injects into every session. |
| [Superpowers](https://github.com/obra/superpowers) | Community | You want a full skills framework instead of five files. I ran it, then turned it off: it duplicated my own planning, testing and debugging skills and added about 4k tokens to every session. |
| [Elephant-Goldfish Model](https://github.com/google/elephant-goldfish-model) | Community (Google org, not an official Google product) | You want spec-first design with stages of fresh-context reviewers. I tested it against one plain fresh-context reviewer on a real plan, and the single reviewer found more real defects for a lot less money. So I kept the idea (step 7 of `plan-first`) and skipped the plugin. |
