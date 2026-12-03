"""Independent validator (M3). A separate model call that never saw the drafting
context, so it can't inherit the draft's blind spots. Returns a pass/fail verdict.
The revision cap that stops a critic<->drafter loop lives in `agent.py`.
"""

from __future__ import annotations

import json
import re

from prompts import CRITIC_SYSTEM


def _text_from_content(content) -> str:
    parts = []
    for block in content:
        if getattr(block, "type", None) == "text":
            parts.append(block.text)
    return "".join(parts)


def review(client, model: str, proposed_output: str, source_data: str) -> dict:
    """Return {"verdict": "pass"|"fail", "reasons": [...]} for a proposed output."""
    resp = client.messages.create(
        model=model,
        max_tokens=1024,
        system=CRITIC_SYSTEM,
        messages=[
            {"role": "user", "content":
                f"SOURCE DATA Cortex used:\n{source_data}\n\n"
                f"CORTEX PROPOSED OUTPUT:\n{proposed_output}"},
        ],
    )
    usage = resp.usage
    raw = _text_from_content(resp.content)
    try:
        verdict = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        # Models sometimes wrap JSON in fences; peel one object out if present.
        match = re.search(r"\{.*\}", raw, flags=re.DOTALL)
        try:
            verdict = json.loads(match.group(0)) if match else None
        except (json.JSONDecodeError, TypeError):
            verdict = None
        if not isinstance(verdict, dict):
            verdict = {"verdict": "fail", "reasons": ["critic returned unparseable output"]}
    verdict["_usage"] = {"prompt": usage.input_tokens, "completion": usage.output_tokens}
    return verdict
