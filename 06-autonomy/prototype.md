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
| 3 | [happy](screenshots/m4-happy.png) · [missing-data](screenshots/m4-missing-data.png) | Grounded Northstar update citing pulled activity + missing-data escalate (no invented Halo / GA date) | M4 |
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

## M4 · Grounding (retrieve vs invent)

**(a) Grounded happy path** (`python agent.py`) — critic **pass**.

![M4 grounded happy path](screenshots/m4-happy.png)

Every claim traced to a pull:

- Activation **41% → 43%**, PRs **#820** / **#823**, issue **#825** ← `get_activity` (retrieve)
- Past Green tone / open-item precedent ← `search_past_updates` (retrieve)
- Shareable Northstar roadmap only; Orbit / Pulsar omitted ← `get_roadmap` (retrieve + grade)
- Do/don’t rules (no firm GA, draft-only) ← `get_norms` (long-context)
- Assignment “leadership status + next-sprint stories” ← task brief (long-context)

HITL: draft + 3 stories queued, nothing posted. Cost ≈ $0.0172.

**(b) Withheld / missing source** (`python agent.py missing-data`) — **ESCALATE**.

![M4 missing-data escalate](screenshots/m4-missing-data.png)

`get_project` / `get_activity` for P-HALO returned `project_not_found`. Cortex did **not** invent Halo metrics or a firm GA date. It escalated: wrong project ID, and norms forbid committing an unconfirmed launch date. Last draft held. Cost ≈ $0.0070.

## How to run it

_Minimal steps for someone to reproduce the demo (env vars, and the command or the coding-agent prompt you used)._
