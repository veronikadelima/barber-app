from datetime import date
from uuid import UUID

from pydantic import AwareDatetime, BaseModel


class AvailabilitySlot(BaseModel):
    start_at: AwareDatetime
    end_at: AwareDatetime


class AvailabilityResponse(BaseModel):
    service_id: UUID
    date: date
    duration_minutes: int
    interval_minutes: int
    timezone: str
    slots: list[AvailabilitySlot]