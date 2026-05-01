# Hackathon Team 10 Project (Owner Activation Coach)

## Goal

Provide an MCP framework and tools to help Commercial Strategy teammates
and Owner Success Managers diagnose why a new Evolve owner is stuck and
produce a personalized plan to get them activated.

**Scope:** Core tier, single-property owners only. The coach focuses on
the pre-activation funnel (signup → listing live on distribution).
Anything post-activation (inquiries, bookings, hosting) is out of scope.

## Design Notes

- Tool descriptions are prompts. The LLM reads them to decide when to call. Each one tells it when to use the tool, not just what it does.
- Required fields are minimal — only owner_id for most. Keeps the LLM from getting stuck on parameter shaping.
- Return shapes aren't in the schema (MCP doesn't formalize output schemas yet) — document them in the server code's docstrings so judges can see them in the demo trace.
- Demo data: hand-picked five Core single-property owner scenarios in `data/*.csv`, covering the three CS-defined demo segments plus an activated control. The CS-provided reference dataset lives in `data/cstrat_segment_export.csv` (not loaded by the server) and shows what real Salesforce-derived data looks like.

## Sharing demo data with reviewers (CS, judges)

The CSVs in `data/` are the source of truth. For non-technical reviewers we
generate a single Excel workbook (`docs/demo_data_review.xlsx`) with one tab
per CSV plus a `Scenarios` tab where reviewers can mark each owner as
realistic and leave notes inline.

**The `.xlsx` is gitignored — regenerate it locally before sharing.**

```bash
# one-time setup
python3 -m venv .venv
.venv/bin/pip install -e ".[dev]"

# regenerate after any edit to data/*.csv
.venv/bin/python scripts/export_review_workbook.py
# → writes docs/demo_data_review.xlsx
```

Then upload the `.xlsx` to Google Drive (auto-converts to Sheets so reviewers
can comment per-cell) or attach directly in email/Slack.

The companion `docs/demo_data_review.md` is the markdown version of the same
content and is committed — link to it in GitLab when you want a read-only
reviewable view.

## Sharing the system prompt with reviewers (CS)

`docs/system_prompt.md` is the source of truth. To get it into Google Docs
for inline comments, export it to HTML and import that:

```bash
.venv/bin/python scripts/export_system_prompt.py
# → writes docs/system_prompt.html (gitignored)
```

Then in Google Drive: **drag the .html file in → right-click → Open with →
Google Docs**. Drive converts it to a Doc with headings, lists, and the
prompt's code block preserved. CS can comment per-paragraph from there.
