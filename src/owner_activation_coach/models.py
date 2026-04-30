from __future__ import annotations

from datetime import date

from pydantic import BaseModel, Field


class OwnerProfile(BaseModel):
    owner_id: str
    name: str
    email: str
    tier: str = Field(description="core or pro")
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
    listing_status: str = Field(description="draft, live, or paused")
    photos_count: int
    description_complete: bool
    pricing_set: bool
    calendar_synced: bool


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
        description="Name of the first incomplete milestone with a blocker_reason set",
    )
    current_blocker_reason: str | None = None


class Booking(BaseModel):
    booking_id: str
    booked_at: date
    checkin_date: date
    checkout_date: date
    status: str


class BookingHistory(BaseModel):
    owner_id: str
    total_bookings: int
    first_booking_date: date | None
    recent_inquiries: int
    inquiry_to_booking_conversion: float | None = Field(
        default=None,
        description="Ratio of converted inquiries to total inquiries; null when there are no inquiries",
    )
    bookings: list[Booking]
