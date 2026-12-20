from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.identity.auth.dependencies import get_current_user

from app.scheduling.appointments.repository import AppointmentRepository
from app.scheduling.appointments.service import AppointmentService
from app.scheduling.appointments.schema import (
    AppointmentCreate,
    AppointmentResponse,
    AppointmentCancelByPhone,
    AppointmentBooking,
)


router = APIRouter(
    prefix="/appointments",
    tags=["Appointments"],
    dependencies=[Depends(get_current_user)],
)

def get_appointment_service(
    db: Session = Depends(get_db),
) -> AppointmentService:
    repository = AppointmentRepository(db)

    return AppointmentService(repository)

@router.post(
    "/",
    response_model=AppointmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_appointment(
    data: AppointmentCreate,
    service: AppointmentService = Depends(get_appointment_service),
):
    return service.create(data)

@router.post(
    "/book",
    response_model=AppointmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def book_appointment(
    data: AppointmentBooking,
    service: AppointmentService = Depends(get_appointment_service),
):
    return service.book(data)

@router.get(
    "/",
    response_model=list[AppointmentResponse],
)
def list_future_appointments(
    customer_id: UUID | None = None,
    appointment_date: date | None = None,
    service: AppointmentService = Depends(get_appointment_service),
):
    return service.get_future(
        customer_id=customer_id,
        appointment_date=appointment_date,
    )

@router.get(
    "/all",
    response_model=list[AppointmentResponse],
)
def list_all_appointments(
    service: AppointmentService = Depends(get_appointment_service),
):
    return service.get_all()

@router.post(
    "/cancel",
    response_model=AppointmentResponse,
)
def cancel_appointment_by_phone(
    data: AppointmentCancelByPhone,
    service: AppointmentService = Depends(get_appointment_service),
):
    return service.cancel_by_phone(
        phone_number=data.phone_number,
        start_at=data.start_at,
    )

@router.get(
    "/{appointment_id}",
    response_model=AppointmentResponse,
)
def get_appointment(
    appointment_id: UUID,
    service: AppointmentService = Depends(get_appointment_service),
):
    return service.get_by_id(appointment_id)

@router.delete(
    "/{appointment_id}",
    response_model=AppointmentResponse,
)
def cancel_appointment(
    appointment_id: UUID,
    service: AppointmentService = Depends(get_appointment_service),
):
    return service.cancel(appointment_id)