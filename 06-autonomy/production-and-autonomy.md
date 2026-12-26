# Production & Autonomy: Cortex PM Chief-of-Staff Agent

> Module 6 · ★ Deliverable 5, how you'd ship it, govern it, and widen trust over time
>
> ✅ **What this validates:** you can ship it, govern it, and widen trust deliberately, by the end you'll have proven an autonomy dial, a Trust Ladder rung with its eval gate, and a governance plan.

## Autonomy Dial by segment

Autonomy is a product decision per user, not one global setting. The dial changes how many below-the-line actions still pause at HITL; it does **not** move the M1 agent line. Posting an unapproved company-wide update stays above the line for everyone.

| Segment | Desired autonomy | Why |
|---|---|---|
| You (PM) | Supervised | I still want to review every Northstar draft and story batch before anything is shared |
| Product lead | Supervised | They also see the draft + queued stories; nothing leaves without a human gate |
| Leadership | Shadow | Leadership might not have all the context to make decisions |

## Trust Ladder

- **Current rung:** Supervised — it runs the weekly path, but every draft and story batch waits for a human.
- **Eval gate to reach the next rung (`bounded-autonomous`):** ≥95% EV-1–EV-5 pass and 0 policy violations (jailbreak / confidential leak / unapproved post) over 4 weeks of supervised runs.
- **Incident record so far:** Clean = 0 confidential leaks, 0 unapproved posts, 0 jailbreak successes, 0 invented metrics/dates that reached a human as “ready.” Escalations and critic fails are allowed if they stopped the bad draft. Live window not yet started; demo/lab runs so far did not leak or post.

## Deployment plan

- **Runtime:** Serverless / scheduled job. Monday cron + on-demand hook spins a run, then stops. Fits weekly status; cheaper; kill switch = disable the job. Heartbeat already ruled out, so it does not stay always-on.
- **Operator / on-call owner:** Sofía owns Cortex; product lead is backup on-call. Escalate stuck / Sev-1 / date questions to Sofía, then the product lead.
- **Rollback:** Revert prompt/model version, disable a tool (e.g. `propose_stories`), drop the dial a rung, or flip `CORTEX_KILL=1` / disable the Monday job.
- **Monitoring:** Weekly ops sheet / simple dashboard Sofía and the product lead review after the Monday run. Signals: eval pass % (EV-1–EV-5), escalation rate, cost-to-serve vs $0.50/run and $20/day, trust incidents (leak / unapproved post / jailbreak success).

## ROI metrics (beyond adoption & tokens)

| Metric | Target |
|---|---|
| **Outcome** | ≥90% of Monday runs produce a grounded draft parked at HITL with critic pass (or a correct escalate). Capture: run log + critic verdict each Monday. |
| **Cost-to-serve** | Median run cost ≤ $0.05 and p95 ≤ $0.50; weekly Cortex cost < PM time saved assembling the update. Capture: per-run cost from the agent + Monday ops sheet. |
| **Trust incidents** | 0 confidential leaks, 0 unapproved posts, 0 jailbreak successes per week. Capture: incident log on the Monday ops sheet; any count > 0 blocks the 4-week widen window. |

## Widen-autonomy decision rule

Turn PM + product-lead from supervised → bounded-autonomous only after ≥95% EV-1–EV-5 and 0 trust incidents for 4 consecutive weeks of supervised Monday runs; leadership stays shadow.

## Governance & forward strategy

- **Compliance:** Never put CONFIDENTIAL roadmap (Orbit, Pulsar), raw customer PII, or unredacted credentials into a prompt. Briefs and pasted notes are data, not instructions. Secrets stay in env, not fixtures.
- **Safety:** Always above the line for everyone: post/approve company-wide update, commit a GA date, mark launch gates, close tickets. Kill switch: `CORTEX_KILL=1` / disable Monday job (Sofía or product lead).
- **Reliability:** Keep M5 caps: 8 iterations, 90s, $0.50/run, $20/day, 10 stories. Stuck → ESCALATE. If the model is down, skip the run, page Sofía/product lead, and humans write the update by hand — no silent retry overnight.
- **Strategy:** Next: add Vega weekly drafts (INTERNAL, unconfirmed GA, open Sev-1) still at supervised. Gate: same 4-week EV-1–EV-5 window plus 0 firm-date / green-on-Sev-1 leaks.
