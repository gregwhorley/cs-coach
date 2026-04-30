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
    ("Inquiries", "inquiries.csv"),
    ("Bookings", "bookings.csv"),
]

SCENARIOS = [
    {
        "owner_id": "1001",
        "name": "Marcus Holloway",
        "tier": "pro",
        "market": "ash-nc (Asheville, NC)",
        "headline": "Stuck waiting on professional photos",
        "key_signal": "Listing in draft, photos_count=0, photos_uploaded blocker",
        "expected_coach_action": "Identify photos as the single blocker; recommend scheduling the photo shoot",
    },
    {
        "owner_id": "1002",
        "name": "Diane Reyes",
        "tier": "core",
        "market": "gat-tn (Gatlinburg, TN)",
        "headline": "Live 89 days, zero inquiries",
        "key_signal": "All upstream milestones complete; first_inquiry blocker = no inquiries received",
        "expected_coach_action": "Flag market/pricing/visibility issue, recommend pricing or photo audit",
    },
    {
        "owner_id": "1003",
        "name": "Akiko Tanaka",
        "tier": "pro",
        "market": "pkc-ut (Park City, UT)",
        "headline": "On track, not stuck — 10 days in",
        "key_signal": "Photos done, pricing in progress with success manager",
        "expected_coach_action": "Recognize on-track trajectory; recommend check-in cadence, no escalation",
    },
    {
        "owner_id": "1004",
        "name": "Robert Chen",
        "tier": "core",
        "market": "obx-nc (Outer Banks, NC)",
        "headline": "Already activated — first booking confirmed",
        "key_signal": "first_booking complete 2026-04-15; 25% inquiry conversion",
        "expected_coach_action": "Say 'no action needed'; optionally flag conversion is on the lower end",
    },
    {
        "owner_id": "1005",
        "name": "Lena Brooks",
        "tier": "pro",
        "market": "bbe-ca (Big Bear, CA)",
        "headline": "Calendar-sync trap — looks healthy, isn't",
        "key_signal": "Listing live, 22 photos, 3 inquiries — all auto-declined; calendar_synced=false (iCal URL invalid)",
        "expected_coach_action": "Read across milestones + property + inquiries; recommend SM walks owner through correct iCal export URL",
    },
]

REVIEW_QUESTIONS = [
    "Is this scenario realistic — do you actually see this pattern with stuck Evolve owners?",
    "Are the milestone names and order canonical to how Evolve internally tracks activation?",
    "Are the blocker reasons phrased the way our internal systems describe them?",
    "Is the tier × market × property type combo plausible?",
    "Is anything missing from the data fields we should add?",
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
        ("Demo data — for Commercial Strategy review", True),
        ("", False),
        ("This workbook contains the fictional owner dataset we use to demo the AI Owner Activation Coach.", False),
        ("Names, emails, and IDs are placeholders — please review the PATTERNS, not the records.", False),
        ("", False),
        ("Tabs in this workbook:", True),
        ("• Scenarios — one row per owner with narrative + a 'Realistic?' / Notes column for you to fill in", False),
        ("• Owners — owner profile fields", False),
        ("• Properties — property + listing-completeness flags", False),
        ("• Milestones — one row per (owner, milestone) with completion + blocker reason", False),
        ("• Inquiries — inquiry log (pending / declined / converted)", False),
        ("• Bookings — confirmed bookings only", False),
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
        "tier",
        "market",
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
            s["tier"],
            s["market"],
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
