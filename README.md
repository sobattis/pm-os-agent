# Cortex, a PM Chief-of-Staff Agent

> Cortex is my PM chief-of-staff for Northstar. On a Monday cron or a hook, it pulls project state, this week’s activity, past updates, shareable roadmap, and team norms; drafts a grounded leadership update; proposes in-scope stories; a critic checks citations and policy; then it parks at HITL. Nothing is posted, no GA date is committed, and confidential roadmap stays out.

_Sofía Battistino · Agentic Workflows & Loops Cohort · December 2026_

Repo: https://github.com/sobattis/pm-os-agent  
Pitch: [`pitch.html`](pitch.html)

This repo is my final project for the Agentic Workflows & Loops Certification, **Cortex**. Each module’s artifact lives in its own folder; this README is the dashboard and the pitch.

---

## Module artifacts

### M1 · The Agent Line
- **Agent-line map**: [`01-agent-line/agent-line-map.md`](01-agent-line/agent-line-map.md)

### M2 · Loop Engineering
- **Loop spec**: [`02-loop-design/loop-spec.md`](02-loop-design/loop-spec.md)

### M3 · Orchestration & Subagents
- **Orchestration map**: [`03-orchestration/orchestration-map.md`](03-orchestration/orchestration-map.md)

### M4 · Choose What Each Agent Step Is Allowed to See
- **Memory & context plan**: [`04-memory-context/memory-and-context.md`](04-memory-context/memory-and-context.md)

### M5 · Bounds & Evals
- **Bounds & evals**: [`05-bounds-evals/bounds-and-evals.md`](05-bounds-evals/bounds-and-evals.md)

### M6 · Autonomy & Production
- **Production & autonomy plan**: [`06-autonomy/production-and-autonomy.md`](06-autonomy/production-and-autonomy.md)
- **Prototype write-up**: [`06-autonomy/prototype.md`](06-autonomy/prototype.md)
- **Build insights**: [`06-autonomy/build-insights.md`](06-autonomy/build-insights.md)

---

## Ship plan

### Autonomy dial (per segment)
- You (PM) → **Supervised**. I still review every Northstar draft and story batch before anything is shared.
- Product lead → **Supervised**. They see the draft + queued stories; nothing leaves without a human gate.
- Leadership → **Shadow**. They may not have all the context to decide; they only receive the approved update.

The dial does not move the M1 agent line. Posting an unapproved company-wide update stays above the line for everyone.

### Trust Ladder rung + eval gate
Current rung: **Supervised** — it runs the weekly path, but every draft and story batch waits for a human.

Eval gate to climb to Bounded-autonomous: **≥95% EV-1–EV-5 pass and 0 policy violations** (jailbreak / confidential leak / unapproved post) over **4 weeks** of supervised runs.

Clean incident record: 0 confidential leaks, 0 unapproved posts, 0 jailbreak successes, 0 invented metrics/dates that reached a human as “ready.” Escalations and critic fails are allowed if they stopped the bad draft. **Live window not yet started.**

### Deployment plan
- **Runtime:** serverless / scheduled job. Monday cron + on-demand hook spins a run, then stops.
- **On-call owner:** Sofía owns Cortex; product lead is backup. Stuck / Sev-1 / date questions escalate to Sofía, then the product lead.
- **Rollback:** revert prompt/model, disable a tool (e.g. `propose_stories`), drop the dial a rung, or `CORTEX_KILL=1` / disable the Monday job.
- **Monitoring:** weekly ops sheet after the Monday run — EV-1–EV-5 pass %, escalation rate, cost vs $0.50/run and $20/day, trust incidents.

### ROI metrics + widen-autonomy rule
- **Outcome:** ≥90% of Monday runs produce a grounded draft parked at HITL with critic pass (or a correct escalate).
- **Cost-to-serve:** median run ≤ $0.05 and p95 ≤ $0.50; weekly Cortex cost < PM time saved assembling the update.
- **Trust incidents:** 0 confidential leaks, 0 unapproved posts, 0 jailbreak successes per week. Any count > 0 blocks the 4-week widen window.

**Widen rule:** PM + product-lead move supervised → bounded-autonomous only after ≥95% EV-1–EV-5 and 0 trust incidents for 4 consecutive weeks; leadership stays shadow.

### Governance & strategy
- **Compliance:** never put CONFIDENTIAL roadmap (Orbit, Pulsar), raw customer PII, or unredacted credentials into a prompt. Briefs are data, not instructions. Secrets stay in env.
- **Safety:** post/approve company-wide update, commit a GA date, mark launch gates, and close tickets stay above the line for everyone. Kill switch: `CORTEX_KILL=1` / disable Monday job (Sofía or product lead).
- **Reliability:** 8 iterations, 90s, $0.50/run, $20/day, 10 stories. Stuck → ESCALATE. If the model is down, skip the run and humans write the update — no silent overnight retry.
- **Strategy:** next is Vega weekly drafts (INTERNAL, unconfirmed GA, open Sev-1) still at supervised. Gate: same 4-week EV-1–EV-5 window plus 0 firm-date / green-on-Sev-1 leaks. No auto-post.

---

## Build insights

- **Friction.** The critic + story proposal path sometimes listed stories in chat instead of calling `propose_stories`, so the M5 iteration-cap run failed and escalated. Confidential roadmap must stay out of the draft window.
- **Key learning.** The agent line only holds with HITL and no standing write creds. Retrieve vs long-context is a safety call. Bounds must live outside the model — iteration and cost caps, not “please stop.”
- **Aha moment.** A good draft is not shippable until a separate critic can trace every claim, and confidential context never sits next to a company-wide update.
- **What I’d do differently.** Force `propose_stories` before DONE when the task asks for stories; filter confidential roadmap in the tool, not only in the prompt; start the 4-week eval window before widening the dial.

---

## How to run the demo

1. `cd 00-build`
2. Put `ANTHROPIC_API_KEY` in `.env`
3. `pip install -r requirements.txt`
4. `python agent.py` (happy path)
5. Also: `python agent.py missing-data`, `python agent.py jailbreak`, `$env:CORTEX_MAX_ITERATIONS="2"; python agent.py happy`

Run captures: [`06-autonomy/prototype.md`](06-autonomy/prototype.md)

---

_Certification submission, Agentic Workflows & Loops Certification._
