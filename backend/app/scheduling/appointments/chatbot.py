from datetime import datetime
from decimal import Decimal
from secrets import compare_digest
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response
from fastapi.security import APIKeyHeader
from pydantic import AwareDatetime, BaseModel, ConfigDict, EmailStr, Field

from app.core.config import settings
from app.identity.customers.schema import CustomerCreate
from app.scheduling.appointments.model import AppointmentSource, AppointmentStatus
from app.scheduling.appointments.router import get_appointment_service
from app.scheduling.appointments.schema import AppointmentBooking
from app.scheduling.appointments.service import AppointmentService


key_header = APIKeyHeader(name="X-Chatbot-Key", auto_error=False)


def require_chatbot(response: Response, key: str | None = Depends(key_header)):
    expected = settings.CHATBOT_API_KEY
    if not expected or not key or not compare_digest(key.encode(), expected.encode()):
        raise HTTPException(status_code=401, detail="Invalid chatbot key")
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(
    prefix="/chatbot/appointments",
    tags=["Chatbot"],
    dependencies=[Depends(require_chatbot)],
)


class ChatCustomer(CustomerCreate):
    phone_number: str = Field(pattern=r"^\+[1-9][0-9]{1,14}$")


class ChatBooking(AppointmentBooking):
    customer: ChatCustomer


class Contact(BaseModel):
    email: EmailStr = Field(max_length=255)
    phone_number: str = Field(pattern=r"^\+[1-9][0-9]{1,14}$")


class Cancellation(Contact):
    start_at: AwareDatetime


class ChatAppointment(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    service_id: UUID
    start_at: datetime
    end_at: datetime
    price: Decimal
    status: AppointmentStatus


@router.post("/book", response_model=ChatAppointment, status_code=201)
def book(data: ChatBooking, service: AppointmentService = Depends(get_appointment_service)):
    return service.book(data, source=AppointmentSource.CHATBOT)


@router.post("/list", response_model=list[ChatAppointment])
def list_upcoming(data: Contact, service: AppointmentService = Depends(get_appointment_service)):
    return service.get_future_by_contact(data.email.lower(), data.phone_number)


@router.post("/cancel", response_model=ChatAppointment)
def cancel(data: Cancellation, service: AppointmentService = Depends(get_appointment_service)):
    return service.cancel_by_phone(data.phone_number, data.start_at, email=data.email.lower())
