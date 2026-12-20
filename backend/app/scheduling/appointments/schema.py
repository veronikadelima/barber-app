from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field

from app.identity.customers.schema import CustomerCreate
from app.scheduling.appointments.model import (
    AppointmentSource,
    AppointmentStatus,
)


class AppointmentBase(BaseModel):
    customer_id: UUID
    service_id: UUID
    start_at: AwareDatetime
    notes: str | None = None


class AppointmentCreate(AppointmentBase):
    pass


class AppointmentResponse(AppointmentBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    end_at: datetime
    duration_minutes: int
    price: Decimal
    status: AppointmentStatus
    source: AppointmentSource
    cancelled_at: datetime | None
    created_at: datetime
    updated_at: datetime


class AppointmentCancelByPhone(BaseModel):
    phone_number: str = Field(
        max_length=16,
        pattern=r"^\+[1-9][0-9]{1,14}$",
    )

    start_at: AwareDatetime


class AppointmentBooking(BaseModel):
    customer: CustomerCreate
    service_id: UUID
    start_at: AwareDatetime
    notes: str | None = None