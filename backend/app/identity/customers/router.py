from uuid import UUID

from fastapi import APIRouter, Depends, status

from app.identity.auth.dependencies import get_current_user
from app.identity.customers.dependencies import get_customer_service
from app.identity.customers.schema import (
    CustomerCreate,
    CustomerUpdate,
    CustomerResponse,
)
from app.identity.customers.service import CustomerService


router = APIRouter(
    prefix="/customers",
    tags=["Customers"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=CustomerResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_customer(
    data: CustomerCreate,
    service: CustomerService = Depends(get_customer_service),
):
    return service.create(data)


@router.get("/", response_model=list[CustomerResponse])
def get_customers(
    service: CustomerService = Depends(get_customer_service),
):
    return service.get_all()


@router.get("/active", response_model=list[CustomerResponse])
def get_active_customers(
    service: CustomerService = Depends(get_customer_service),
):
    return service.get_active()


@router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(
    customer_id: UUID,
    service: CustomerService = Depends(get_customer_service),
):
    return service.get_by_id(customer_id)


@router.patch("/{customer_id}", response_model=CustomerResponse)
def update_customer(
    customer_id: UUID,
    data: CustomerUpdate,
    service: CustomerService = Depends(get_customer_service),
):
    return service.update(customer_id, data)


@router.patch(
    "/{customer_id}/activate",
    response_model=CustomerResponse,
)
def activate_customer(
    customer_id: UUID,
    service: CustomerService = Depends(get_customer_service),
):
    return service.activate(customer_id)


@router.patch(
    "/{customer_id}/deactivate",
    response_model=CustomerResponse,
)
def deactivate_customer(
    customer_id: UUID,
    service: CustomerService = Depends(get_customer_service),
):
    return service.deactivate(customer_id)