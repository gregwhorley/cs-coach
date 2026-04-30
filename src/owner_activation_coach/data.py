from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "data"


def _parse_date(value: str) -> date | None:
    value = value.strip()
    if not value:
        return None
    return date.fromisoformat(value)


def _parse_bool(value: str) -> bool:
    return value.strip().lower() == "true"


def _read_csv(name: str) -> list[dict[str, str]]:
    path = DATA_DIR / name
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_owners() -> dict[str, dict]:
    rows = _read_csv("owners.csv")
    return {
        r["owner_id"]: {
            "owner_id": r["owner_id"],
            "name": r["name"],
            "email": r["email"],
            "tier": r["tier"],
            "market_id": r["market_id"],
            "signup_date": _parse_date(r["signup_date"]),
            "success_manager": r["success_manager"],
        }
        for r in rows
    }


def load_properties() -> dict[str, list[dict]]:
    rows = _read_csv("properties.csv")
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(r["owner_id"], []).append(
            {
                "property_id": r["property_id"],
                "owner_id": r["owner_id"],
                "property_type": r["property_type"],
                "bedrooms": int(r["bedrooms"]),
                "bathrooms": int(r["bathrooms"]),
                "listing_status": r["listing_status"],
                "photos_count": int(r["photos_count"]),
                "description_complete": _parse_bool(r["description_complete"]),
                "pricing_set": _parse_bool(r["pricing_set"]),
                "calendar_synced": _parse_bool(r["calendar_synced"]),
            }
        )
    return out


def load_milestones() -> dict[str, list[dict]]:
    rows = _read_csv("activation_milestones.csv")
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(r["owner_id"], []).append(
            {
                "milestone": r["milestone"],
                "completed": _parse_bool(r["completed"]),
                "completed_at": _parse_date(r["completed_at"]),
                "blocker_reason": r["blocker_reason"].strip() or None,
            }
        )
    return out


def load_bookings() -> dict[str, list[dict]]:
    rows = _read_csv("bookings.csv")
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(r["owner_id"], []).append(
            {
                "booking_id": r["booking_id"],
                "owner_id": r["owner_id"],
                "property_id": r["property_id"],
                "booked_at": _parse_date(r["booked_at"]),
                "checkin_date": _parse_date(r["checkin_date"]),
                "checkout_date": _parse_date(r["checkout_date"]),
                "status": r["status"],
            }
        )
    return out


def load_inquiries() -> dict[str, list[dict]]:
    rows = _read_csv("inquiries.csv")
    out: dict[str, list[dict]] = {}
    for r in rows:
        out.setdefault(r["owner_id"], []).append(
            {
                "inquiry_id": r["inquiry_id"],
                "owner_id": r["owner_id"],
                "property_id": r["property_id"],
                "inquired_at": _parse_date(r["inquired_at"]),
                "status": r["status"],
            }
        )
    return out
