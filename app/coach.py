"""Owner Activation Coach — Anthropic-SDK runtime.

Wraps the existing tools.py functions with a manual tool-use loop. The MCP
server stays as the architecture story for hackathon judges; this module is
what the Streamlit POC actually calls so CS doesn't need Claude Desktop.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable

import anthropic

from owner_activation_coach import tools as coach_tools

MODEL = "claude-sonnet-4-6"
MAX_TOKENS = 2048

ROOT = Path(__file__).resolve().parents[1]
SYSTEM_PROMPT_PATH = ROOT / "docs" / "system_prompt.md"

# Tool definitions in Anthropic format. Mirrors tools.json semantically but
# uses input_schema (Anthropic) instead of inputSchema (MCP).
TOOLS: list[dict[str, Any]] = [
    {
        "name": "get_owner_profile",
        "description": (
            "Fetch a Core-tier Evolve owner's profile: name, market, signup "
            "date, primary contact, and assigned success manager. Use this "
            "first for any owner question to ground all subsequent reasoning. "
            "Tier is always 'core' — flag any other value as out of scope."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "owner_id": {
                    "type": "string",
                    "description": "Evolve internal owner ID",
                }
            },
            "required": ["owner_id"],
        },
    },
    {
        "name": "get_owner_properties",
        "description": (
            "List the property associated with a Core single-property owner. "
            "Returns property_type, bedrooms/bathrooms, listing_stage (e.g. "
            "'Onboarding', 'QA Completed', 'Full Distribution'), and "
            "photos_count. If more than one property is returned, flag the "
            "account as out of scope."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"owner_id": {"type": "string"}},
            "required": ["owner_id"],
        },
    },
    {
        "name": "get_activation_status",
        "description": (
            "Return the owner's progress through the Core activation milestone "
            "checklist (in order: onboarding_fee_paid, questionnaire_submitted, "
            "sca_approval, permits_obtained, photos_uploaded, pricing_set, "
            "calendar_synced, listing_live). Each milestone has: name, "
            "completed (bool), completed_at (nullable), and blocker_reason "
            "(nullable). Use this to pinpoint where the owner stalled and "
            "what's blocking the next step."
        ),
        "input_schema": {
            "type": "object",
            "properties": {"owner_id": {"type": "string"}},
            "required": ["owner_id"],
        },
    },
]


@dataclass
class CoachEvent:
    """Event yielded back to the UI as the coach loop runs."""

    kind: str  # "tool_call" | "tool_result" | "tool_error" | "usage" | "final"
    payload: dict[str, Any]


def load_system_prompt() -> str:
    """Extract the prompt body from inside the first fenced code block in
    docs/system_prompt.md. Everything outside that fence is project doc."""
    md = SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")
    match = re.search(r"```\n(.*?)\n```", md, re.DOTALL)
    if not match:
        raise RuntimeError(
            f"No fenced prompt block found in {SYSTEM_PROMPT_PATH}"
        )
    return match.group(1)


def _execute_tool(name: str, tool_input: dict[str, Any]) -> str:
    """Dispatch to the existing pure-Python tools layer and serialize."""
    if name == "get_owner_profile":
        return coach_tools.get_owner_profile(tool_input["owner_id"]).model_dump_json()
    if name == "get_owner_properties":
        props = coach_tools.get_owner_properties(tool_input["owner_id"])
        return json.dumps([p.model_dump(mode="json") for p in props], default=str)
    if name == "get_activation_status":
        return coach_tools.get_activation_status(tool_input["owner_id"]).model_dump_json()
    raise ValueError(f"Unknown tool: {name}")


def run_coach(
    user_message: str,
    *,
    api_key: str | None = None,
) -> Iterable[CoachEvent]:
    """Run the agentic loop, yielding events as tool calls / results stream
    in. Final response text is yielded as kind='final'.

    The system prompt + tool definitions are sent with cache_control on every
    call so the prefix stays cached across turns within a session.
    """
    client = anthropic.Anthropic(api_key=api_key) if api_key else anthropic.Anthropic()
    system_prompt = load_system_prompt()
    messages: list[dict[str, Any]] = [{"role": "user", "content": user_message}]

    max_iterations = 10
    for _ in range(max_iterations):
        response = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=[
                {
                    "type": "text",
                    "text": system_prompt,
                    "cache_control": {"type": "ephemeral"},
                }
            ],
            tools=TOOLS,
            messages=messages,
        )

        yield CoachEvent(
            kind="usage",
            payload={
                "input_tokens": response.usage.input_tokens,
                "output_tokens": response.usage.output_tokens,
                "cache_creation_input_tokens": getattr(
                    response.usage, "cache_creation_input_tokens", 0
                ),
                "cache_read_input_tokens": getattr(
                    response.usage, "cache_read_input_tokens", 0
                ),
            },
        )

        if response.stop_reason == "end_turn":
            text = next(
                (b.text for b in response.content if b.type == "text"),
                "",
            )
            yield CoachEvent(kind="final", payload={"text": text})
            return

        if response.stop_reason != "tool_use":
            yield CoachEvent(
                kind="final",
                payload={
                    "text": f"_Coach stopped unexpectedly: {response.stop_reason}_"
                },
            )
            return

        tool_uses = [b for b in response.content if b.type == "tool_use"]
        messages.append({"role": "assistant", "content": response.content})

        results = []
        for tu in tool_uses:
            yield CoachEvent(
                kind="tool_call",
                payload={"name": tu.name, "input": tu.input, "id": tu.id},
            )
            try:
                result = _execute_tool(tu.name, tu.input)
                results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": tu.id,
                        "content": result,
                    }
                )
                yield CoachEvent(
                    kind="tool_result",
                    payload={"name": tu.name, "id": tu.id, "result": result},
                )
            except Exception as exc:  # noqa: BLE001 - surfaced to LLM
                err = f"{type(exc).__name__}: {exc}"
                results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": tu.id,
                        "content": err,
                        "is_error": True,
                    }
                )
                yield CoachEvent(
                    kind="tool_error",
                    payload={"name": tu.name, "id": tu.id, "error": err},
                )

        messages.append({"role": "user", "content": results})

    yield CoachEvent(
        kind="final",
        payload={
            "text": "_Coach exceeded max tool-call iterations without finishing._"
        },
    )


def list_demo_owners() -> list[dict[str, str]]:
    """Read owners.csv directly so the UI doesn't need to hit the tool layer
    just to populate a dropdown."""
    import csv

    owners_csv = ROOT / "data" / "owners.csv"
    with owners_csv.open(newline="", encoding="utf-8") as f:
        return [
            {
                "owner_id": row["owner_id"],
                "label": f"{row['owner_id']} — {row['name']} ({row['market_id']})",
                "name": row["name"],
                "market_id": row["market_id"],
            }
            for row in csv.DictReader(f)
        ]


__all__ = [
    "CoachEvent",
    "MODEL",
    "TOOLS",
    "list_demo_owners",
    "load_system_prompt",
    "run_coach",
]


def _self_check(api_key: str | None = None) -> None:  # pragma: no cover
    """Smoke test: run the coach against owner 1003 and print events."""
    for evt in run_coach(
        "Diagnose owner 1003 and produce an activation plan.",
        api_key=api_key,
    ):
        print(f"[{evt.kind}] {json.dumps(evt.payload, default=str)[:300]}")


if __name__ == "__main__":  # pragma: no cover
    import os
    import sys

    _self_check(api_key=os.environ.get("ANTHROPIC_API_KEY"))
    sys.exit(0)
