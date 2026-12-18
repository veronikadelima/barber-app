from uuid import UUID

from fastapi import APIRouter, Depends, status

from app.catalog.services.dependencies import get_service_service
from app.catalog.services.schema import (
    ServiceCreate,
    ServiceUpdate,
    ServiceResponse,
)
from app.catalog.services.service import ServiceService
from app.identity.auth.dependencies import get_current_user


router = APIRouter(
    prefix="/services",
    tags=["Services"],
)


@router.get(
    "/",
    response_model=list[ServiceResponse],
)
def get_active_services(
    service: ServiceService = Depends(get_service_service),
):
    return service.get_active()


@router.get(
    "/all",
    response_model=list[ServiceResponse],
    dependencies=[Depends(get_current_user)],
)
def get_all_services(
    service: ServiceService = Depends(get_service_service),
):
    return service.get_all()


@router.get(
    "/{service_id}",
    response_model=ServiceResponse,
    dependencies=[Depends(get_current_user)],
)
def get_service(
    service_id: UUID,
    service: ServiceService = Depends(get_service_service),
):
    return service.get_by_id(service_id)


@router.post(
    "/",
    response_model=ServiceResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(get_current_user)],
)
def create_service(
    data: ServiceCreate,
    service: ServiceService = Depends(get_service_service),
):
    return service.create(data)


@router.patch(
    "/{service_id}",
    response_model=ServiceResponse,
    dependencies=[Depends(get_current_user)],
)
def update_service(
    service_id: UUID,
    data: ServiceUpdate,
    service: ServiceService = Depends(get_service_service),
):
    return service.update(service_id, data)


@router.patch(
    "/{service_id}/activate",
    response_model=ServiceResponse,
    dependencies=[Depends(get_current_user)],
)
def activate_service(
    service_id: UUID,
    service: ServiceService = Depends(get_service_service),
):
    return service.activate(service_id)


@router.patch(
    "/{service_id}/deactivate",
    response_model=ServiceResponse,
    dependencies=[Depends(get_current_user)],
)
def deactivate_service(
    service_id: UUID,
    service: ServiceService = Depends(get_service_service),
):
    return service.deactivate(service_id)