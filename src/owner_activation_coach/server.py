from __future__ import annotations

from datetime import date

from mcp.server.fastmcp import FastMCP

from . import tools
from .models import ActivationStatus, BookingHistory, OwnerProfile, Property

mcp = FastMCP("owner-activation-coach")


@mcp.tool()
def get_owner_profile(owner_id: str) -> OwnerProfile:
    """Fetch an Evolve owner's core profile: name, tier, market, signup date,
    primary contact channel, and assigned success manager. Use this first for
    any owner question to ground all subsequent reasoning."""
    return tools.get_owner_profile(owner_id)


@mcp.tool()
def get_owner_properties(owner_id: str) -> list[Property]:
    """List all properties associated with an owner, including listing status
    (draft/live/paused), completeness flags (photos, description, pricing,
    calendar), property type, and bedrooms/bathrooms. Use this to identify
    listing-side blockers."""
    return tools.get_owner_properties(owner_id)


@mcp.tool()
def get_activation_status(owner_id: str) -> ActivationStatus:
    """Return the owner's progress through the activation milestone checklist.
    Each milestone has: name, completed (bool), completed_at (nullable), and
    blocker_reason (nullable string). Use this to pinpoint where the owner
    stalled."""
    return tools.get_activation_status(owner_id)


@mcp.tool()
def get_owner_bookings(owner_id: str, since: date | None = None) -> BookingHistory:
    """Return booking history for an owner: total bookings, first booking date
    (null if none), recent inquiries, and booking-to-inquiry conversion. Use
    this to confirm whether 'no first booking' is the actual problem or if
    it's already resolved. `since` is an optional ISO date; defaults to owner
    signup date."""
    return tools.get_owner_bookings(owner_id, since=since)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
