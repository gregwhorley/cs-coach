from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from . import tools
from .models import ActivationStatus, OwnerProfile, Property

mcp = FastMCP("owner-activation-coach")


@mcp.tool()
def get_owner_profile(owner_id: str) -> OwnerProfile:
    """Fetch a Core-tier Evolve owner's core profile: name, market, signup
    date, primary contact, and assigned success manager. Use this first for
    any owner question to ground all subsequent reasoning. Tier is always
    'core' — flag any other value as out of scope."""
    return tools.get_owner_profile(owner_id)


@mcp.tool()
def get_owner_properties(owner_id: str) -> list[Property]:
    """List the property associated with a Core single-property owner.
    Returns property_type, bedrooms/bathrooms, listing_stage (e.g.
    'Onboarding', 'QA Completed', 'Full Distribution'), and photos_count.
    If more than one property is returned, flag the account as out of scope
    (we only coach single-property Core owners)."""
    return tools.get_owner_properties(owner_id)


@mcp.tool()
def get_activation_status(owner_id: str) -> ActivationStatus:
    """Return the owner's progress through the Core activation milestone
    checklist (in order):
      1. onboarding_fee_paid    — $250 fee, auto-creates Photography case
      2. questionnaire_submitted — property questionnaire via Owner App
      3. sca_approval            — signup completed, opportunity Closed-Won
      4. permits_obtained        — jurisdiction permits/licenses
      5. photos_uploaded         — Photography case closed + edits done
      6. pricing_set             — Rate Assessment case completed
      7. calendar_synced         — owner opens availability
      8. listing_live            — distributed to Evolve.com / Airbnb / VRBO
    Each milestone has: name, completed (bool), completed_at (nullable),
    and blocker_reason (nullable). Use this to pinpoint where the owner
    stalled and what's blocking the next step."""
    return tools.get_activation_status(owner_id)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
