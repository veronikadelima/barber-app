from datetime import time

from sqlalchemy import Boolean, CheckConstraint, Integer, Time
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base
from app.shared.mixins import UUIDMixin, TimestampMixin


class BusinessHours(UUIDMixin, TimestampMixin, Base):
    __tablename__ = "business_hours"

    __table_args__ = (
        CheckConstraint(
            "day_of_week BETWEEN 0 AND 6",
            name="ck_business_hours_day_of_week",
        ),
        CheckConstraint(
            "opening_time < closing_time",
            name="ck_business_hours_time_range",
        ),
    )

    day_of_week: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    opening_time: Mapped[time] = mapped_column(
        Time,
        nullable=False,
    )

    closing_time: Mapped[time] = mapped_column(
        Time,
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    def activate(self) -> None:
        self.is_active = True

    def deactivate(self) -> None:
        self.is_active = False
