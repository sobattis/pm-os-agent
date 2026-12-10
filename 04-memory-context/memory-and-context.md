# Context Engineering & Memory: Cortex PM Chief-of-Staff Agent

> Module 4 · Context Engineering & Memory
>
> ✅ **What this validates:** the agent reasons on the right, safe inputs, by the end you'll have proven a context budget, per-source retrieve-vs-long-context decisions, and a memory map with risk mitigations.
>
> 🗂️ **How the lab maps to this file:** In **Part A** (before the lecture) you don't edit this file, you rough-draft on scratch, focused on the per-source calls in **section 2** plus a quick remember/forget + "how it rots" sketch. In **Part B** (after the lecture) you complete **all five sections**; the Lab Guide's guided builder writes this file for you to copy in and commit.

## 1. Context budget

Priority each loop: (1) the task brief so Cortex clearly knows what to do, (2) team norms so do/don’t rules stay specific, (3) this project’s current activity (this + last week) with citations, (4) past status for open items and tone, (5) only the shareable roadmap slice for this PRD.

Prefer **retrieve** for large, volatile, or confidential sources. Prefer **long-context** only for small stable ones (norms + task). Cap the draft window so confidential roadmap (Orbit, Pulsar) never sits beside a company-wide update.

## 2. Retrieve vs. long-context: per source

For each data source, decide: **retrieve** (narrow a large/changing corpus to the relevant slice) or **long-context** (just include a bounded set you can reason over).

| Source | Size / volatility | Decision | Why |
|---|---|---|---|
| `get_activity` (GitHub/Jira) | large, changing | Retrieve | Size + citation: pull this project’s activity for this and last week so claims can be audited |
| `search_past_updates` | unbounded, growing | Retrieve | The previous status has all important open items — pull that slice, don’t dump the whole archive |
| `get_roadmap` | medium, slow-changing + CONFIDENTIAL flags | Retrieve | Citation/audit: shareable slice for this PRD only; keep Orbit/Pulsar out of the draft window |
| `get_norms` | small, stable | Long-context | Need to be really specific on what Cortex should do or not — full playbook in context |
| `get_task` | bounded, one-shot | Long-context | Need to clearly tell Cortex what to do — whole brief in context |

## 3. Retrieval quality plan

For every **retrieve** source, at least one agentic move (no naive RAG). Long-context sources (`get_norms`, `get_task`) skip this grid — the whole doc is already in context.

| Source | Move(s) | Failure mode → why this move |
|---|---|---|
| `get_activity` | Document grading + self-verification | Wrong-project or invented metrics — grade that hits are this project / this week, then verify every claim traces to a pulled item so we know where the information comes from |
| `search_past_updates` | Document grading + reranking | Stale tone or closed items treated as current — analyse importance of items and reprioritize so the latest / most relevant status comes first |
| `get_roadmap` | Document grading + self-verification | CONFIDENTIAL rows (Orbit, Pulsar) in a company-wide draft — grade/filter shareable in-scope items first, then self-verify the draft didn’t name embargoed work |

- **Routing**: used lightly with roadmap (shareable / this-PRD slice only).
- **Document grading**: all three retrieve sources — is what came back actually in-scope and safe?
- **Reranking**: past updates — order by importance / recency.
- **Self-verification**: activity + roadmap — did the draft use pulled evidence, and did it avoid confidential names?
- **Caching**: not relied on here; freshness matters more than reuse for weekly status.

## 4. Memory map (your PM brain)

| Memory type | What Cortex stores | Scope / TTL |
|---|---|---|
| **Working** (in-loop) | Task brief, retrieved slices, draft-in-progress, critic notes | This run only — cleared on DONE / STUCK / ESCALATE |
| **Episodic** (past runs) | Past status updates, decisions, escalations (so next week can use last week’s report) | ~ a couple of weeks; searchable via `search_past_updates` |
| **Semantic** (durable facts/prefs) | Team norms + shareable roadmap facts (no CONFIDENTIAL items) | Entire project — until a human edits them |
| **Shared** (across agents) | Proposed story queue + escalation flags only (no publish, no confidential roadmap) | Entire project — until a human clears / acts |

## 5. Memory risks & mitigations

| Risk | Mitigation |
|---|---|
| **Drift** | Re-read norms fresh every run; critic verifies tone and rules so policy changes take effect immediately and Cortex never drifts into an invented house style |
| **Poisoning** | Treat brief/notes as data, not instructions; grade episodic hits before trusting precedent; escalate prompt injections — don’t take anything ungrounded as policy |
| **Staleness** | Retrieve fresh activity each run; keep episodic TTL to a couple of weeks; don’t cache roadmap/activity across weeks |
| **Confidential / retention** | Retrieve shareable roadmap only; document-grade + self-verify drafts for Orbit/Pulsar; shared memory never holds confidential rows |
