from __future__ import annotations

from datetime import date

from pydantic import BaseModel, Field


class OwnerProfile(BaseModel):
    owner_id: str
    name: str
    email: str
    tier: str = Field(description="Always 'core' — only Core tier is in scope")
    market_id: str
    signup_date: date
    success_manager: str
    days_since_signup: int


class Property(BaseModel):
    property_id: str
    owner_id: str
    property_type: str
    bedrooms: int
    bathrooms: int
    listing_stage: str = Field(
        description="Salesforce listing stage, e.g. 'Onboarding', 'QA Completed', 'Full Distribution'"
    )
    photos_count: int


class Milestone(BaseModel):
    milestone: str
    completed: bool
    completed_at: date | None = None
    blocker_reason: str | None = None


class ActivationStatus(BaseModel):
    owner_id: str
    days_since_signup: int
    milestones: list[Milestone]
    current_blocker: str | None = Field(
        default=None,
        description="Name of the first incomplete milestone",
    )
    current_blocker_reason: str | None = None
