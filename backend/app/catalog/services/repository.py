from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.catalog.services.model import Service


class ServiceRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, service: Service) -> Service:
        self.db.add(service)
        self.db.flush()
        self.db.refresh(service)

        return service

    def get_by_id(
        self,
        service_id: UUID,
        *,
        for_update: bool = False,
    ) -> Service | None:
        statement = select(Service).where(
            Service.id == service_id
        )

        if for_update:
            statement = (
                statement
                .with_for_update()
                .execution_options(populate_existing=True)
            )

        return self.db.scalar(statement)

    def get_all(self) -> list[Service]:
        statement = select(Service).order_by(
            Service.name.asc()
        )

        return list(self.db.scalars(statement).all())

    def get_active(self) -> list[Service]:
        statement = (
            select(Service)
            .where(Service.is_active.is_(True))
            .order_by(Service.name.asc())
        )

        return list(self.db.scalars(statement).all())

    def update(self, service: Service) -> Service:
        self.db.flush()
        self.db.refresh(service)

        return service