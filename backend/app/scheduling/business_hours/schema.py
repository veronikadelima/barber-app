from datetime import datetime, time
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator


class BusinessHoursBase(BaseModel):
    day_of_week: int = Field(ge=0, le=6)
    opening_time: time
    closing_time: time

    @field_validator("opening_time", "closing_time")
    @classmethod
    def validate_local_time(cls, value: time) -> time:
        if value.tzinfo is not None:
            raise ValueError("Time must not contain timezone information")

        return value


class BusinessHoursCreate(BusinessHoursBase):

    @model_validator(mode="after")
    def validate_time_range(self) -> "BusinessHoursCreate":
        if self.opening_time >= self.closing_time:
            raise ValueError("Opening time must be before closing time")

        return self


class BusinessHoursUpdate(BusinessHoursBase):
    day_of_week: int | None = Field(default=None, ge=0, le=6)
    opening_time: time | None = None
    closing_time: time | None = None

    @field_validator(
        "day_of_week",
        "opening_time",
        "closing_time",
        mode="before",
    )
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")

        return value

    @model_validator(mode="after")
    def validate_time_range(self) -> "BusinessHoursUpdate":
        if (
            self.opening_time is not None
            and self.closing_time is not None
            and self.opening_time >= self.closing_time
        ):
            raise ValueError("Opening time must be before closing time")

        return self


class BusinessHoursResponse(BusinessHoursBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime