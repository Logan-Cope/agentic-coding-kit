---
name: get-unstuck
description: 'Use to keep autonomous work moving WITHOUT thrashing. The gear-shift that detects when iteration has stalled and changes tactics instead of either quitting early or grinding forever on a dead approach. Trigger when work is stuck: the same fix tried repeatedly with no progress, a build that won''t go green after real effort, an approach ballooning past its plan, or genuine uncertainty about whether to keep going. Default is to KEEP GOING; this skill only intervenes when progress has actually stalled.'
---

# Get Unstuck

This is **not a brake.** Its default is *keep going*. The single thing it watches is **measurable progress**, because that's what separates the work you want from the work that wastes you.

## The core distinction
- **Productive iteration:** the verifier shows movement. Failing tests dropping (8, then 3, then 0), errors resolving one by one, the output getting closer to the criteria. **This should run as long as the needle moves.** This is the autonomous grind that climbs the hill, so do not interrupt it. Being midway through a hard problem is not being stuck.
- **Thrash:** repeated attempts with the needle *frozen*. The same test still red after several different tries, the same error reappearing in new forms, going in circles. This feels like effort but burns tokens for nothing. **This is the only thing this skill acts on.**

## When progress has actually stalled, change tactics (don't stop)
The first response to a stall is never "give up." It's to shift approach:
- Form a genuinely *different* hypothesis, not the same idea harder.
- Step back to the plan. Maybe the approach itself is wrong and needs re-planning.
- Spawn a fresh-context subagent to look without the baggage of failed attempts.
- Escalate to a stronger model, or widen the search to assumptions you've been treating as fixed.

**Two-strikes rule, per approach:** after two failed attempts at one idea, the next move MUST be a different idea or a tactic shift, never the same idea a third time. Cycling through *different* approaches is how hard problems actually get solved; repeating *one* approach is the thrash.

## Escalate to the human only for a genuine blocker
Stop and ask only when continuing autonomously isn't possible or wise:
- A decision you're not positioned to make (product tradeoff, irreversible action).
- A missing credential, access, or external dependency.
- Multiple *distinct* approaches have all stalled, so the problem may be mis-framed.

When you do escalate, hand over a short writeup: what was tried, why each genuinely different approach failed, 2 options with tradeoffs, and a recommendation. This is a decision point, not a dead end.

## The hard backstop: a safety net, not a leash
Set a turn or budget ceiling for unattended runs (`max_turns` and budget limits in the Agent SDK; a token-ceiling hook in the CLI). Set it wherever you're comfortable; generous is fine. When it's hit, stop and report rather than silently continuing. This exists so you can *safely leave a build running*: the real risk in a long unattended run isn't stopping too early, it's spinning undetected and waking up to a bill for plausible-looking nothing. The cap is what makes hands-off iteration safe to trust.
