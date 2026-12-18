from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.exceptions import (
    AppError,
    ConflictError,
    NotFoundError,
    UnauthorizedError,
    ForbiddenError,
    ValidationError,
)


ERROR_STATUS_CODES: dict[type[Exception], int] = {
    NotFoundError: 404,
    ConflictError: 409,
    UnauthorizedError: 401,
    ForbiddenError: 403,
    ValidationError: 422,
}


async def app_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    status_code = ERROR_STATUS_CODES.get(type(exc), 500)

    detail = (
        str(exc)
        if status_code != 500
        else "Internal server error"
    )

    headers = (
        {"WWW-Authenticate": "Bearer"}
        if status_code == 401
        else None
    )

    return JSONResponse(
        status_code=status_code,
        content={"detail": detail},
        headers=headers,
    )


async def validation_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    if not isinstance(exc, RequestValidationError):
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )

    errors = []

    for error in exc.errors():
        errors.append(
            {
                "loc": error["loc"],
                "type": error["type"],
                "msg": "Invalid field value",
            }
        )

    return JSONResponse(
        status_code=422,
        content={"detail": errors},
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(
        AppError,
        app_exception_handler,
    )

    app.add_exception_handler(
        RequestValidationError,
        validation_exception_handler,
    )