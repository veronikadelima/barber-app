from uuid import UUID

from fastapi import APIRouter, Depends, Path, status

from app.identity.auth.dependencies import get_current_user
from app.scheduling.business_hours.dependencies import (
    get_business_hours_service,
)
from app.scheduling.business_hours.schema import (
    BusinessHoursCreate,
    BusinessHoursUpdate,
    BusinessHoursResponse,
)
from app.scheduling.business_hours.service import BusinessHoursService


router = APIRouter(
    prefix="/business-hours",
    tags=["Business Hours"],
    dependencies=[Depends(get_current_user)],
)

@router.post(
    "/",
    response_model=BusinessHoursResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_business_hours(
    data: BusinessHoursCreate,
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.create(data)

@router.get("/", response_model=list[BusinessHoursResponse])
def get_all_business_hours(
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.get_all()

@router.get("/active", response_model=list[BusinessHoursResponse])
def get_active_business_hours(
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.get_active()

@router.get(
    "/day/{day_of_week}",
    response_model=list[BusinessHoursResponse],
)
def get_business_hours_by_day(
    day_of_week: int = Path(..., ge=0, le=6),
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.get_by_day(day_of_week)

@router.get(
    "/day/{day_of_week}/active",
    response_model=list[BusinessHoursResponse],
)
def get_active_business_hours_by_day(
    day_of_week: int = Path(..., ge=0, le=6),
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.get_active_by_day(day_of_week)

@router.get(
    "/{business_hours_id}",
    response_model=BusinessHoursResponse,
)
def get_business_hours_by_id(
    business_hours_id: UUID,
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.get_by_id(business_hours_id)

@router.patch(
    "/{business_hours_id}",
    response_model=BusinessHoursResponse,
)
def update_business_hours(
    business_hours_id: UUID,
    data: BusinessHoursUpdate,
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.update(business_hours_id, data)

@router.patch(
    "/{business_hours_id}/activate",
    response_model=BusinessHoursResponse,
)
def activate_business_hours(
    business_hours_id: UUID,
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.activate(business_hours_id)

@router.patch(
    "/{business_hours_id}/deactivate",
    response_model=BusinessHoursResponse,
)
def deactivate_business_hours(
    business_hours_id: UUID,
    service: BusinessHoursService = Depends(get_business_hours_service),
):
    return service.deactivate(business_hours_id)