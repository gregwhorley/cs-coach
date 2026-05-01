from __future__ import annotations

from datetime import date

from . import data
from .models import (
    ActivationStatus,
    Milestone,
    OwnerProfile,
    Property,
)

_OWNERS = data.load_owners()
_PROPERTIES = data.load_properties()
_MILESTONES = data.load_milestones()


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
