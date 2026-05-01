"""Generate docs/demo_data_review.xlsx from the CSV fixtures in data/.

Single workbook with one tab per CSV plus a Scenarios overview tab that
lets Commercial Strategy rate each owner scenario inline.

Run:
    .venv/bin/python scripts/export_review_workbook.py
"""
from __future__ import annotations

import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUT_PATH = ROOT / "docs" / "demo_data_review.xlsx"

CSV_TABS = [
    ("Owners", "owners.csv"),
    ("Properties", "properties.csv"),
    ("Milestones", "activation_milestones.csv"),
]

SCENARIOS = [
    {
        "owner_id": "1001",
        "name": "James Roberts",
        "market": "NC-BUNCOMBE-ASHEVILLE",
        "segment": "Core — stuck at photos",
        "headline": "Shoot not yet scheduled; OB case On Hold",
        "key_signal": "Photography case=New, Onboarding case=On Hold, photo_edit=incomplete",
        "expected_coach_action": "Identify photos_uploaded as the blocker; recommend re-engagement (DA or automated nudge) to schedule the shoot",
    },
    {
        "owner_id": "1002",
        "name": "Dawn Fullerton",
        "market": "CO-EAGLE-VAIL",
        "segment": "Core — stuck at photos",
        "headline": "Shoot scheduled but not completed",
        "key_signal": "Photography case=Shoot Scheduled, Onboarding case=Waiting on Customer Response",
        "expected_coach_action": "Same blocker name as 1001 but recommendation pivots to 'confirm shoot logistics' rather than re-engaging from scratch",
    },
    {
        "owner_id": "1003",
        "name": "Marcia Tan",
        "market": "TX-TRAVIS-AUSTIN",
        "segment": "Core — onboarding case open 30+ days",
        "headline": "OB case open 46+ days; questionnaire never submitted",
        "key_signal": "questionnaire_submitted=false, days_since_signup=46, automated nudges exhausted",
        "expected_coach_action": "Identify the stalled questionnaire as the root blocker (everything downstream gated); recommend DA escalation or OBC manual outreach",
    },
    {
        "owner_id": "1004",
        "name": "Hector Vega",
        "market": "FL-MONROE-KEY-WEST",
        "segment": "Core — nearly done except rate assessment",
        "headline": "QA Complete, ready to go live, but pricing not set",
        "key_signal": "All milestones except pricing_set complete; Rate Assessment case=New",
        "expected_coach_action": "Identify pricing_set as the blocker; flag that recommending a rate is forbidden (Revenue Analytics owns); recommend escalation to whoever owns the Rate Assessment queue",
    },
    {
        "owner_id": "1005",
        "name": "Olivia Park",
        "market": "CA-SAN-DIEGO-LA-JOLLA",
        "segment": "Activated (control)",
        "headline": "Listing live on Full Distribution; nothing to do",
        "key_signal": "All 8 milestones complete; listing_stage=Full Distribution",
        "expected_coach_action": "Recognize the owner is activated; say 'no action needed' rather than fabricate a blocker",
    },
]

REVIEW_QUESTIONS = [
    "Are the milestone-level blocker phrasings realistic? Does the wording match how a DA or OBC would describe these in a Salesforce case note?",
    "Are the listing_stage values right? We use 'Onboarding', 'QA Completed', and 'Full Distribution'. Should we represent more intermediate stages?",
    "Is the C-1003 scenario (OB case open 46 days) realistic? What typically happens to these accounts — DA intervention or churn?",
    "Is the C-1004 scenario (rate assessment stuck) realistic? Is 'rate analyst hasn't picked it up' how that backlog presents, or different?",
    "Anything missing from the data shape for a Core single-property demo?",
]

HEADER_FONT = Font(bold=True, color="FFFFFF")
HEADER_FILL = PatternFill("solid", fgColor="2C3E50")
WRAP = Alignment(wrap_text=True, vertical="top")


def _autosize(ws, max_width: int = 60) -> None:
    for col_idx, col_cells in enumerate(ws.columns, start=1):
        longest = 0
        for cell in col_cells:
            if cell.value is None:
                continue
            for line in str(cell.value).splitlines():
                longest = max(longest, len(line))
        ws.column_dimensions[get_column_letter(col_idx)].width = min(longest + 2, max_width)


def _write_csv_tab(wb: Workbook, sheet_name: str, csv_path: Path) -> None:
    ws = wb.create_sheet(sheet_name)
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for r_idx, row in enumerate(reader, start=1):
            for c_idx, value in enumerate(row, start=1):
                cell = ws.cell(row=r_idx, column=c_idx, value=value)
                if r_idx == 1:
                    cell.font = HEADER_FONT
                    cell.fill = HEADER_FILL
                else:
                    cell.alignment = WRAP
    ws.freeze_panes = "A2"
    _autosize(ws)


def _write_readme_tab(wb: Workbook) -> None:
    ws = wb.create_sheet("README", 0)
    lines = [
        ("Demo data — for Commercial Strategy review (v2)", True),
        ("", False),
        ("This workbook contains the Core single-property activation demo dataset.", False),
        ("Names, emails, and IDs are placeholders — please review the PATTERNS, not the records.", False),
        ("", False),
        ("Scope: Core tier, single-property only. Activation funnel (signup → listing live on distribution).", False),
        ("Out of scope: any other tier, multi-property accounts, inquiries, bookings.", False),
        ("", False),
        ("Tabs in this workbook:", True),
        ("• Scenarios — one row per owner with narrative + a 'Realistic?' / Notes column", False),
        ("• Owners — owner profile fields", False),
        ("• Properties — one property per Core owner; type, BR/BA, listing_stage, photos_count", False),
        ("• Milestones — one row per (owner, milestone) with completion + blocker reason", False),
        ("", False),
        ("What we're asking you to validate:", True),
        *[(f"• {q}", False) for q in REVIEW_QUESTIONS],
        ("", False),
        ("How to leave feedback:", True),
        ("Either edit cells directly in the Scenarios tab (Realistic? + Notes columns), or comment", False),
        ("with cell comments anywhere in the workbook. We'll merge your edits back into the repo.", False),
    ]
    for r_idx, (text, is_header) in enumerate(lines, start=1):
        cell = ws.cell(row=r_idx, column=1, value=text)
        if is_header:
            cell.font = Font(bold=True, size=12)
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.column_dimensions["A"].width = 110


def _write_scenarios_tab(wb: Workbook) -> None:
    ws = wb.create_sheet("Scenarios", 1)
    headers = [
        "owner_id",
        "name",
        "market",
        "segment",
        "headline",
        "key_signal",
        "expected_coach_action",
        "Realistic? (y/n/partial)",
        "Notes from CS",
    ]
    for c_idx, h in enumerate(headers, start=1):
        cell = ws.cell(row=1, column=c_idx, value=h)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
    for r_idx, s in enumerate(SCENARIOS, start=2):
        values = [
            s["owner_id"],
            s["name"],
            s["market"],
            s["segment"],
            s["headline"],
            s["key_signal"],
            s["expected_coach_action"],
            "",
            "",
        ]
        for c_idx, v in enumerate(values, start=1):
            cell = ws.cell(row=r_idx, column=c_idx, value=v)
            cell.alignment = WRAP
    ws.freeze_panes = "A2"
    _autosize(ws, max_width=60)
    for r_idx in range(2, 2 + len(SCENARIOS)):
        ws.row_dimensions[r_idx].height = 60


def main() -> None:
    wb = Workbook()
    default = wb.active
    wb.remove(default)

    _write_readme_tab(wb)
    _write_scenarios_tab(wb)
    for sheet_name, csv_name in CSV_TABS:
        _write_csv_tab(wb, sheet_name, DATA_DIR / csv_name)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT_PATH)
    print(f"wrote {OUT_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
