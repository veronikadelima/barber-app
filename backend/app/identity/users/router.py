from uuid import UUID

from fastapi import APIRouter, Depends, Response, status

from app.identity.auth.dependencies import get_current_user
from app.identity.users.dependencies import get_user_service
from app.identity.users.schema import (
    UserCreate,
    UserUpdate,
    UserResponse,
)
from app.identity.users.service import UserService


router = APIRouter(
    prefix="/users",
    tags=["Users"],
    dependencies=[Depends(get_current_user)],
)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_user(
    data: UserCreate,
    service: UserService = Depends(get_user_service),
):
    return service.create(data)


@router.get("/", response_model=list[UserResponse])
def get_users(
    service: UserService = Depends(get_user_service),
):
    return service.get_all()


@router.get("/{user_id}", response_model=UserResponse)
def get_user(
    user_id: UUID,
    service: UserService = Depends(get_user_service),
):
    return service.get_by_id(user_id)


@router.patch("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: UUID,
    data: UserUpdate,
    service: UserService = Depends(get_user_service),
):
    return service.update(user_id, data)


@router.patch("/{user_id}/activate", response_model=UserResponse)
def activate_user(
    user_id: UUID,
    service: UserService = Depends(get_user_service),
):
    return service.activate(user_id)


@router.patch("/{user_id}/deactivate", response_model=UserResponse)
def deactivate_user(
    user_id: UUID,
    service: UserService = Depends(get_user_service),
):
    return service.deactivate(user_id)


@router.delete(
    "/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def delete_user(
    user_id: UUID,
    service: UserService = Depends(get_user_service),
):
    service.soft_delete(user_id)

    return Response(
        status_code=status.HTTP_204_NO_CONTENT,
    )


@router.patch("/{user_id}/restore", response_model=UserResponse)
def restore_user(
    user_id: UUID,
    service: UserService = Depends(get_user_service),
):
    return service.restore(user_id)
