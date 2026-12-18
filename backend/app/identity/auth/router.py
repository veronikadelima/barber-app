from fastapi import APIRouter, Depends

from app.identity.auth.dependencies import (
    get_auth_service,
    get_current_user,
)
from app.identity.auth.schema import LoginRequest, TokenResponse
from app.identity.auth.service import AuthService
from app.identity.users.model import User
from app.identity.users.schema import UserResponse


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post("/login", response_model=TokenResponse)
def login(
    data: LoginRequest,
    service: AuthService = Depends(get_auth_service),
) -> TokenResponse:
    return service.login(data)


@router.get("/me", response_model=UserResponse)
def get_me(
    current_user: User = Depends(get_current_user),
) -> User:
    return current_user