# Build Insights: Cortex PM Chief-of-Staff Agent

> Module 6 · ★ Deliverable 4, what you learned building it
>
> ✅ **What this validates:** you can reflect on what building it taught you, by the end you'll have proven the friction, the learning, and the aha that changes how you'd design your next agent.

## Friction

The critic + story proposal path — it sometimes listed stories in chat instead of calling `propose_stories`, so the M5 iteration-cap run failed and escalated. Also: confidential roadmap must stay out of the draft window.

## Learning

1. The agent line only holds if HITL + no standing write creds enforce it.
2. Retrieve vs long-context is a safety call, not just a cost call.
3. Bounds must live outside the model — iteration/cost caps, not “please stop.”

## Aha moment

A good draft is not shippable until a separate critic can trace every claim, and confidential context never sits next to a company-wide update.

## What you'd do differently

Force `propose_stories` before DONE when the task asks for stories; filter confidential roadmap in the tool, not only in the prompt; start the 4-week eval window before widening the dial.
