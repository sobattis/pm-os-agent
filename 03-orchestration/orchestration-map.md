# Orchestration Map: Cortex PM Chief-of-Staff Agent

> Module 3 · Orchestration & Subagents, ★ Deliverable 3
>
> ✅ **What this validates:** nothing advances unchecked, by the end you'll have proven a justified topology, a roster, and a validator with a defined fail action.
>
> Builds on your M2 Loop Spec. Only split one agent into a team when there's a real reason, coordination has a cost.

## 1. Why split? (or why not)

Cortex stays the helper that gathers the facts and writes the weekly update. One extra helper is added, a checker who did not write the draft, because the draft needs that separate check before it reaches me.

A researcher, a writer, and a controller are not justified right now. Splitting the jobs is not necessary. The sources are read in order, not at the same time, and it is not clear the reading is too much for one helper.

## 2. Topology

**Pattern:** One helper plus one checker.

```
[Monday cron or your request]
  → [Cortex: reads the sources, writes the weekly update and the stories]
  → [Checker]
       fail → back to Cortex, up to 2 rewrites, then to you
       pass → [your review] → queued, nothing sent
```

GitHub is read first, then the other sources. If the sources disagree, that comes to you.

## 3. Roster

| Agent / subagent | Responsibility | Runs which Loop Spec |
|---|---|---|
| Cortex | Gathers the facts and writes the weekly update and the stories | Your Loop Spec |
| Checker | Checks the draft before it reaches you | The four checks in Field 5 |

## 4. Communication & hand-offs

Inside this program, not a separate messaging setup. Cortex passes the pulled sources and the draft to the checker. On a failure, only the short list of what failed comes back. On a pass, the draft waits for you. Nothing is sent.

## 5. The validator

- **What the critic checks:** The update names the right project and the real PR or issue IDs. Every number comes from something Cortex pulled. The story batch stays inside the cap. Cortex makes no commitment it is not allowed to make, such as a launch date. These are the basic checks. If the report does not contain concrete user stories, dates, and status, it is not worth reading.
- **Fail action:** Send it back to be rewritten, so the agent sees the mistake and has a chance to correct the report. It gets two chances. If it is still wrong, it comes to me, because the mistake is probably in the source.
- **Pass action:** It waits for my review. Nothing is sent.

## 6. State: shared vs isolated

Both see the source information and the draft, so Cortex understands a little of the reasoning and can correct the report. The checker's full private thoughts stay private.

## 7. Cost & latency budget

A clean draft adds one checker call before it reaches me. At worst there are two checker calls and one rewrite, then the draft comes to me. That fits my orchestration loop, and the cost is not really high. The worst case we ran was about $0.03 and under a minute. This limit is the one to enforce later.
