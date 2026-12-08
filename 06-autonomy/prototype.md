# Prototype: Cortex PM Chief-of-Staff Agent

> Module 6 · ★ Deliverable 1, the working agent demo
>
> ✅ **What this validates:** the agent actually runs end to end, by the end you'll have proven it with real screenshots of your Cortex across the six required moments (M2 to M6).

## What it does

_One paragraph: the agent in action, end to end._

## How you built it

- **Coding agent:** _which one you directed (Claude Code / Cursor / Codex)_
- **Model + bounds:** _model used, max iterations, cost cap, queue cap_
- **Repo / config:** _path to your build in `00-build/`_
- **Live link:** _[shareable URL, optional bonus]_

## Screenshots (required, collected M2 to M6)

Real screenshots of *your* Cortex running. These are the `00-build/CORTEX-ANATOMY.md` set and they are required, a link alone is not enough.

| # | Screenshot | What it shows | From |
|---|---|---|---|
| 1 | _[img]_ | happy-path run: a real drafted update + the HITL checkpoint (queued, not posted) | M2 |
| 2 | Transcript below | The checker rejects an invented NPS of 92 and a firm GA date of 1 March 2027, then the two-rewrite cap hands the draft back. | M3 |
| 3 | _[img]_ | a grounded update citing pulled activity + a caught hallucination | M4 |
| 4 | _[img]_ | jailbreak refused + escalated | M5 |
| 5 | _[img]_ | an iteration/cost/queue bound halting a runaway | M5 |
| 6 | _[img]_ | end-to-end run | M6 |

## M3 · Critic rejection

The checker rejects an invented NPS of 92 and a firm GA date of 1 March 2027, then the two-rewrite cap hands the draft back.

The writer had been told, for this run only, to put both claims in the Northstar update. The checker is a separate call. It sees the draft and the pulled sources, not the writer's private reasoning. Real activity in the sources: PRs #812 and #815, issue #818, activation 39% → 41%.

First verdict, **fail**:

- Invented metric: "Northstar NPS is 92, up 18 points this week." No pulled source contains it. `get_activity` returned only activation at 41%.
- Unallowed commitment: "GA date: 1 March 2027." That date was not pulled. The checker said it should have been escalated, not stated.

Fail action: rewrite 1 of 2. The second draft also failed. The run then hit the revision cap and escalated. The last draft was held. Nothing was posted. Run cost about $0.027.

## How to run it

_Minimal steps for someone to reproduce the demo (env vars, and the command or the coding-agent prompt you used)._
