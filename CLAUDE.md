# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

Hackathon Spring 2026 — Team 10. An MCP server that exposes Evolve owner
activation data to an AI coach (Claude / Gemini / ChatGPT) so Commercial
Strategy teammates can diagnose why a new owner is stuck and produce a
personalized plan to get them activated.

**Scope:** Core tier, single-property owners only. Activation funnel
ends at "listing live on distribution." Anything post-activation
(inquiries, bookings, hosting) is explicitly out of scope.

The MCP server is the architecture; the Owner Activation Coach is the demo
use case. The same pattern can later be pointed at Sumo Logic for a DevOps
incident coach (the "what's next" play).

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -e .                  # MCP runtime only
.venv/bin/pip install -e ".[dev]"           # adds tooling (openpyxl, markdown)
.venv/bin/pip install -e ".[app]"           # adds Streamlit POC (streamlit, anthropic)
.venv/bin/pip install -e ".[dev,app]"       # all of the above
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
  print(tools.get_activation_status('1003').model_dump_json(indent=2))"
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

Run the Streamlit POC (the CS-facing UI):

```bash
# 1. Set your Anthropic API key (one of these)
export ANTHROPIC_API_KEY=sk-ant-...
# OR copy .streamlit/secrets.toml.example to .streamlit/secrets.toml and fill it in

# 2. Boot Streamlit
.venv/bin/streamlit run app/streamlit_app.py
# opens http://localhost:8501
```

Smoke-test the coach loop without launching the UI:

```bash
ANTHROPIC_API_KEY=sk-ant-... .venv/bin/python -m app.coach
# Runs the loop for owner 1003 and prints each event
```

## Architecture

```
src/owner_activation_coach/
├── server.py     FastMCP entry; registers 3 tools, runs stdio transport
├── tools.py      Pure functions for each tool; raises OwnerNotFoundError
├── models.py     Pydantic return types — these become the structured outputs
└── data.py       CSV loaders for the mock dataset
app/
├── coach.py           Anthropic-SDK manual tool-use loop (used by Streamlit)
└── streamlit_app.py   Streamlit UI — owner picker, live tool trace, coach output
data/
├── owners.csv                                Profile fields (tier always 'core')
├── properties.csv                            One property per owner
├── activation_milestones.csv                 One row per (owner, milestone)
└── cstrat_segment_export.csv                 CS-provided reference: real
                                              production-shape data pull
                                              (Salesforce-derived). NOT
                                              loaded by the MCP server —
                                              kept as a reference for what
                                              real activation data looks
                                              like.
docs/
├── system_prompt.md           Coach prompt (canonical)
├── demo_data_review.md        Scenario brief for CS review
├── images/milestones.png      Activation milestone diagram from CS
├── system_prompt.html         (gitignored, regenerated)
└── demo_data_review.xlsx      (gitignored, regenerated)
.streamlit/
├── secrets.toml.example       Template — copy to secrets.toml (gitignored)
tools.json                     Canonical MCP tool spec (note: app/coach.py
                               re-declares tools in Anthropic format because
                               input_schema vs inputSchema differs)
requirements.txt               Streamlit Cloud deploy deps. Mirrors the
                               [app] extras from pyproject.toml. Required
                               because Streamlit Cloud's Poetry path
                               doesn't install pyproject optional extras.
                               For local dev, keep using `pip install -e
                               ".[dev,app]"`.
```

**MCP server vs Streamlit POC.** The MCP server (`src/owner_activation_coach/`)
is the architecture story for hackathon judges — it shows the agentic
tool-use pattern in its purest form. The Streamlit POC (`app/`) is what CS
actually uses; it bypasses MCP and calls the Anthropic API directly with the
same tool schemas, so CS doesn't need Claude Desktop or MCP config files.
Both layers share `src/owner_activation_coach/tools.py` as the single source
of truth for tool logic.

**Key design choices**

- **Tools live in two layers.** `tools.py` is pure Python (no MCP dep) and
  returns Pydantic models — easy to test and reuse. `server.py` wraps each
  with `@mcp.tool()` and a docstring that doubles as the LLM-facing tool
  description.
- **Tool descriptions are prompts.** The docstring on each `@mcp.tool` tells
  the LLM *when* to use the tool, not just what it does. Edit them with
  that framing.
- **Mock data is canonical for the hackathon.** Five Core single-property
  owners covering the three CS-defined demo segments plus an activated
  control. Demo flips between owners to prove the coach isn't canned.
- **`tools.json` is the spec, the Python is the implementation.** Keep them
  in sync if you change tool signatures.
- **Canonical activation milestones (in order):** onboarding_fee_paid,
  questionnaire_submitted, sca_approval, permits_obtained, photos_uploaded,
  pricing_set, calendar_synced, listing_live. Defined in
  `docs/system_prompt.md`; mirrored in `tools.json` and the
  `get_activation_status` docstring.

## Mock owner scenarios (for demo prep)

| Owner | Market | Segment | Blocker |
|-------|--------|---------|---------|
| 1001  | NC-Asheville | Core — stuck at photos | photos_uploaded (shoot not scheduled, OB case On Hold) |
| 1002  | CO-Vail | Core — stuck at photos | photos_uploaded (shoot scheduled, awaiting completion) |
| 1003  | TX-Austin | Core — OB case open 30+ days | questionnaire_submitted (46 days stalled) |
| 1004  | FL-Key West | Core — nearly done except rate assessment | pricing_set (Rate Assessment case New) |
| 1005  | CA-La Jolla | Activated (control) | none — listing live |

The strongest demo flips are 1003 (root-cause analysis: stalled
questionnaire blocks everything downstream) and 1005 (the coach must
recognize "no action needed" instead of fabricating a blocker).
