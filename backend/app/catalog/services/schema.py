from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ServiceBase(BaseModel):
    name: str = Field(min_length=2, max_length=150)

    description: str | None = None

    duration_minutes: int = Field(
        gt=0,
        le=2147483647,
    )

    price: Decimal = Field(
        ge=0,
        max_digits=10,
        decimal_places=2,
    )

    @field_validator("name", mode="before")
    @classmethod
    def normalize_name(cls, value):
        if isinstance(value, str):
            return value.strip()

        return value


class ServiceCreate(ServiceBase):
    pass


class ServiceUpdate(ServiceBase):
    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=150,
    )

    duration_minutes: int | None = Field(
        default=None,
        gt=0,
        le=2147483647,
    )

    price: Decimal | None = Field(
        default=None,
        ge=0,
        max_digits=10,
        decimal_places=2,
    )

    @field_validator(
        "name",
        "duration_minutes",
        "price",
        mode="before",
    )
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Field cannot be null")

        return value


class ServiceResponse(ServiceBase):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime