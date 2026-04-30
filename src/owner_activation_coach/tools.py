from __future__ import annotations

from datetime import date

from . import data
from .models import (
    ActivationStatus,
    Booking,
    BookingHistory,
    Milestone,
    OwnerProfile,
    Property,
)

_OWNERS = data.load_owners()
_PROPERTIES = data.load_properties()
_MILESTONES = data.load_milestones()
_BOOKINGS = data.load_bookings()
_INQUIRIES = data.load_inquiries()


class OwnerNotFoundError(ValueError):
    """Raised when an owner_id has no record in the activation dataset."""


def _today() -> date:
    return date.today()


def get_owner_profile(owner_id: str) -> OwnerProfile:
    row = _OWNERS.get(owner_id)
    if row is None:
        raise OwnerNotFoundError(f"No owner found with owner_id={owner_id!r}")
    return OwnerProfile(
        **row,
        days_since_signup=(_today() - row["signup_date"]).days,
    )


def get_owner_properties(owner_id: str) -> list[Property]:
    if owner_id not in _OWNERS:
        raise OwnerNotFoundError(f"No owner found with owner_id={owner_id!r}")
    rows = _PROPERTIES.get(owner_id, [])
    return [Property(**r) for r in rows]


def get_activation_status(owner_id: str) -> ActivationStatus:
    owner = _OWNERS.get(owner_id)
    if owner is None:
        raise OwnerNotFoundError(f"No owner found with owner_id={owner_id!r}")

    rows = _MILESTONES.get(owner_id, [])
    milestones = [Milestone(**r) for r in rows]

    current_blocker: str | None = None
    current_blocker_reason: str | None = None
    for m in milestones:
        if not m.completed:
            current_blocker = m.milestone
            current_blocker_reason = m.blocker_reason
            break

    return ActivationStatus(
        owner_id=owner_id,
        days_since_signup=(_today() - owner["signup_date"]).days,
        milestones=milestones,
        current_blocker=current_blocker,
        current_blocker_reason=current_blocker_reason,
    )


def get_owner_bookings(owner_id: str, since: date | None = None) -> BookingHistory:
    owner = _OWNERS.get(owner_id)
    if owner is None:
        raise OwnerNotFoundError(f"No owner found with owner_id={owner_id!r}")

    cutoff = since or owner["signup_date"]

    bookings_raw = _BOOKINGS.get(owner_id, [])
    bookings = [
        Booking(
            booking_id=b["booking_id"],
            booked_at=b["booked_at"],
            checkin_date=b["checkin_date"],
            checkout_date=b["checkout_date"],
            status=b["status"],
        )
        for b in bookings_raw
        if b["booked_at"] >= cutoff
    ]

    inquiries_raw = _INQUIRIES.get(owner_id, [])
    relevant_inquiries = [i for i in inquiries_raw if i["inquired_at"] >= cutoff]

    converted = sum(1 for i in relevant_inquiries if i["status"] == "converted")
    inquiry_count = len(relevant_inquiries)
    conversion = (converted / inquiry_count) if inquiry_count else None

    booked_dates = sorted(b.booked_at for b in bookings)
    first_booking_date = booked_dates[0] if booked_dates else None

    return BookingHistory(
        owner_id=owner_id,
        total_bookings=len(bookings),
        first_booking_date=first_booking_date,
        recent_inquiries=inquiry_count,
        inquiry_to_booking_conversion=conversion,
        bookings=bookings,
    )
