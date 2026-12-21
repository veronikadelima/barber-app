from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database.session import get_db

from app.scheduling.availability.schema import AvailabilityResponse
from app.scheduling.availability.service import AvailabilityService


router = APIRouter(
    prefix="/availability",
    tags=["Availability"],
)


def get_availability_service(
    db: Session = Depends(get_db),
) -> AvailabilityService:

    return AvailabilityService(db)


@router.get(
    "/",
    response_model=AvailabilityResponse,
)
def get_availability(
    service_id: UUID,
    target_date: date = Query(alias="date"),
    service: AvailabilityService = Depends(
        get_availability_service
    ),
) -> AvailabilityResponse:

    return service.get_availability(
        service_id=service_id,
        target_date=target_date,
    )