# Agent Line Map: Cortex PM Chief-of-Staff Agent

> Module 1 · The Agent Line
>
> ✅ **What this validates:** every risky action has a clear owner, by the end you'll have proven an above/below-the-line map with HITL checkpoints, scored on reversibility, blast radius, and measurability.

## The workflow, decision by decision

List every discrete decision or action in your agent's workflow, then score each one and place it **above** the line (a human owns it) or **below** (the agent owns it). Borderline calls get an HITL checkpoint.

| Decision / action | Reversibility (H/M/L) | Blast radius (H/M/L) | Measurability (H/M/L) | Above / Below | HITL? |
|---|---|---|---|---|---|
| Pull project state + recent GitHub/Jira activity | H | L | H | Below | · |
| Decide which context is relevant | M | M | L | Above | required |
| Draft the leadership status update | H | M | M | Below | spot-check |
| Decide tone / commitment level | M | M | L | Above | required |
| Flag at-risk items and escalations | H | L | H | Below | · |
| Choose what to escalate | M | H | M | Above | required |
| Propose a story batch from the PRD (within cap) | H | M | M | Below | spot-check |
| Post an update / approve a company-wide one | L | H | M | Above | required |

## Agent anatomy (sketch)

- **Model:** Fast default for routine data retrieval and structured drafting (speed and low cost); escalate to a frontier model for nuanced judgment such as tone, risk, and commitment language.
- **Tools:** Project + activity lookup (read) · past-update search · roadmap · team norms · capped story proposal. No post, create, or merge tools.
- **Memory:** Persist durable PM brain only — roadmap, decision log, and team norms. Purge per-run project pulls, drafts, and raw activity after the run.
- **Loop:** _placeholder, defined in M2 loop-spec.md_
- **Bounds:** _placeholder, defined in M5 bounds-and-evals.md_
- **Evals:** _placeholder, defined in M5 bounds-and-evals.md_

## The golden rule, applied

- Pull project state sits below the line because it is high to reverse, has a low blast radius, and is high to verify; deciding factor: blast radius (read-only).
- Decide which context is relevant sits above the line because it is medium to reverse, has a medium blast radius, and is low to verify; deciding factor: measurability (you often cannot see what was left out).
- Draft the leadership status update sits below the line with a HITL spot-check because it is high to reverse, has a medium blast radius, and is medium to verify; deciding factor: blast radius (a draft can bias the next step unless a human reviews it before anything is shared).
- Decide tone and commitment level sits above the line because it is medium to reverse, has a medium blast radius, and is low to verify; deciding factor: measurability (soft overconfidence and implied dates are hard to catch in a full text review).
- Flag at-risk items sits below the line because it is high to reverse, has a low blast radius, and is high to verify; deciding factors: blast radius and measurability (warning-only in a draft, and easy to check against the metric, date, or ticket).
- Choose what to escalate sits above the line because it is medium to reverse, has a high blast radius, and is medium to verify; deciding factor: blast radius (the wrong call creates panic or hides a real risk outside the team).
- Propose a story batch sits below the line with a HITL spot-check because it is high to reverse, has a medium blast radius, and is medium to verify; deciding factor: reversibility (the team can reject or edit the capped proposal before anything is built).
- Post or approve a company-wide update sits above the line because it is low to reverse, has a high blast radius, and is medium to verify; deciding factor: blast radius (uncontrolled release damage can be severe).

## Hardest call

Draft the leadership status update. I first saw it as a clear Below because I would be the one reviewing the update and then sharing it with leadership. Then I realized that without a checkpoint, the agent could send the summary to everybody without my review. That is why I added a HITL spot-check: Cortex drafts, I review before anything is shared.
