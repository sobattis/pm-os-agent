# Loop Spec: Cortex PM Chief-of-Staff Agent

> Module 2 · Loop Engineering, ★ Deliverable 2
>
> ✅ **What this validates:** the agent knows when to run and when to stop, by the end you'll have proven a one-page Loop Spec with a trigger, a definition of "done," and explicit stop conditions.
>
> Your one-page blueprint for how the work you handed to the agent (M1) actually *runs*.
> An agent is just a prompt that fires itself, this spec says when it fires, what "done" means, and what it needs to do the job. Living document; refine as the course progresses.

## 1. Trigger & loop type

**Chosen type:** Hook, plus a Monday cron.

**Why:** The hook is so I can get the update whenever I need it. The Monday cron is because leadership needs the update that day. Cortex queues the draft; I still send it.

**Ruled out:** Heartbeat. I don't need to watch what's new on the projects all the time.

**Dedupe:** If the first run for that request already returned 200, Cortex does not ask again.

## 2. Goal / definition of done

One run is done when all Jira tickets and GitHub activity are scanned, classified, and analyzed, Cortex generates the weekly status update and proposed ticket updates in the expected format, passes the critic check, and queues the deliverable for my review with zero external actions posted.

## 3. Stop conditions

| Condition | What it looks like | What happens |
|---|---|---|
| **Success** | The report is finished and ready for my approval: critic passed, queued, nothing posted. | Stop. |
| **Stuck / give up** | A problem retrieving Jira or GitHub data. | Stop and log. Do not invent the missing data. |
| **Escalate to human** | Ambiguous or high-risk judgment (tone, escalations, launch dates), or a safety limit (`MAX_ITERATIONS`, `MAX_REVISIONS` = 2, `COST_CAP_USD`). | Come to me with the last draft. HITL from the agent line. |

## 4. State

The model should remember what has been consolidated, not only the basic facts, and not the draft, because a leftover draft can confuse the next run. Across runs, keep last week's approved update, the roadmap, the decision log, team norms, the output rules, and the classified summary (themes, blockers, metrics). Raw Jira and GitHub pulls, and the unapproved draft, are cleared when the run ends so one project's notes do not leak into the next.

## 5. The five things a loop can lean on

_`state` is always-on. `connectors` only if you already have one wired (e.g. a Jira key or Google MCP), otherwise just note it as a plan. `skills`, `subagents`, `work tree` scale with autonomy; "not needed yet, because…" is a valid answer._

| Component | For Cortex |
|---|---|
| **Work tree** (isolated workspace per run, a git worktree) | Not needed yet, because each run only drafts and queues; nothing is committed or posted. |
| **Skills** (reusable capabilities) | Not needed yet, because the template, language, and story-batch cap live in the prompt and the norms. |
| **Plugins / connectors** (tools & access, optional if you don't have one yet) | A plan, not wired yet. Read-only Jira and GitHub when a key exists. Today the run uses the fixture tools. |
| **Subagents** (independent check when the loop can't grade itself) | The critic is the check required in §2. Fleet design waits for Module 3 (`03-orchestration/orchestration-map.md`). |
| **State tracking** | Consolidated memory in §4. Raw pulls and the unapproved draft are scoped to one run, then cleared. |

> Context plan (M4) and the hand-off to bounds & evals (M5) come in later modules, you'll add them to their own deliverables then, not here.

## Link to live loop

_[path to your agent in `00-build/`]_
