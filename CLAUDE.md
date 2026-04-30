# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Hackathon Spring 2026 — Team 10. An MCP server that exposes Evolve owner
activation data to an AI coach (Claude / Gemini / ChatGPT) so Commercial
Strategy teammates can diagnose why a new owner is stuck and produce a
personalized plan to first booking.

The MCP server is the architecture; the Owner Activation Coach is the demo
use case. The same pattern can later be pointed at Sumo Logic for a DevOps
incident coach (the "what's next" play).

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -e .          # runtime only
.venv/bin/pip install -e ".[dev]"   # adds tooling (openpyxl, etc.)
```

Requires Python ≥ 3.11.

## Run

Stdio transport (the way Claude Desktop / IDE clients connect):

```bash
.venv/bin/owner-activation-coach
# or
.venv/bin/python -m owner_activation_coach.server
```

Inspect tools without a client:

```bash
.venv/bin/python -c "import asyncio; from owner_activation_coach.server import mcp; \
  print(asyncio.run(mcp.list_tools()))"
```

Smoke-test the tool layer directly (bypasses MCP, hits the data layer):

```bash
.venv/bin/python -c "from owner_activation_coach import tools; \
  print(tools.get_activation_status('1005').model_dump_json(indent=2))"
```

Regenerate the CS review workbook after editing any CSV in `data/`. The
`.xlsx` is gitignored — always regenerate locally before sharing with
reviewers; never commit it.

```bash
.venv/bin/python scripts/export_review_workbook.py
# writes docs/demo_data_review.xlsx (gitignored)
```

Regenerate the Google-Docs-importable HTML version of the system prompt
after editing `docs/system_prompt.md`. The `.html` is gitignored.

```bash
.venv/bin/python scripts/export_system_prompt.py
# writes docs/system_prompt.html (gitignored)
# upload to Drive → right-click → Open with → Google Docs
```

## Architecture

```
src/owner_activation_coach/
├── server.py     FastMCP entry; registers tools, runs stdio transport
├── tools.py      Pure functions for each tool; raises OwnerNotFoundError
├── models.py     Pydantic return types — these become the structured outputs
└── data.py       CSV loaders for the mock dataset
data/             Mock owner data, one CSV per entity (owners, properties,
                  activation_milestones, inquiries, bookings)
docs/             system_prompt.md — the coach prompt for CS review
tools.json        Canonical tool spec; src/server.py is the implementation
```

**Key design choices**

- **Tools live in two layers.** `tools.py` is pure Python (no MCP dep) and
  returns Pydantic models — easy to test and reuse. `server.py` wraps each
  with `@mcp.tool()` and a docstring that doubles as the LLM-facing tool
  description.
- **Tool descriptions are prompts.** The docstring on each `@mcp.tool` tells
  the LLM *when* to use the tool, not just what it does. Edit them with that
  framing.
- **Mock data is canonical for the hackathon.** Five owners, each with a
  distinct activation blocker scenario (photos missing, market saturation,
  on-track, already activated, calendar-sync trap). Demo flips between
  owners to prove the coach isn't canned.
- **`tools.json` is the spec, the Python is the implementation.** Keep them
  in sync if you change tool signatures.

## Mock owner scenarios (for demo prep)

| Owner | Tier | Scenario |
|-------|------|----------|
| 1001  | pro  | Stuck at photos — awaiting professional shoot |
| 1002  | core | Listing live 89 days, zero inquiries (market issue) |
| 1003  | pro  | Recently signed up, on track, pricing in progress |
| 1004  | core | Already activated, first booking confirmed |
| 1005  | pro  | Calendar-sync trap — listing live but iCal URL is wrong, inquiries auto-decline |

Owner 1005 is the strongest demo: the coach has to read across milestones,
property flags, and inquiry data to spot the subtle blocker.
