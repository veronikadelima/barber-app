from uuid import UUID

from app.catalog.services.model import Service
from app.catalog.services.repository import ServiceRepository
from app.catalog.services.schema import ServiceCreate, ServiceUpdate
from app.core.exceptions import NotFoundError, ValidationError


class ServiceService:
    def __init__(self, repository: ServiceRepository):
        self.repository = repository
        self.db = repository.db

    def create(self, data: ServiceCreate) -> Service:
        service = Service(**data.model_dump())

        service = self.repository.create(service)

        self.db.commit()

        return service

    def get_by_id(self, service_id: UUID) -> Service:
        service = self.repository.get_by_id(service_id)

        if service is None:
            raise NotFoundError("Service not found")

        return service

    def get_all(self) -> list[Service]:
        return self.repository.get_all()

    def get_active(self) -> list[Service]:
        return self.repository.get_active()

    def update(
        self,
        service_id: UUID,
        data: ServiceUpdate,
    ) -> Service:
        service = self.get_by_id(service_id)

        changes = data.model_dump(exclude_unset=True)

        for field, value in changes.items():
            setattr(service, field, value)

        service = self.repository.update(service)

        self.db.commit()

        return service

    def activate(self, service_id: UUID) -> Service:
        service = self.get_by_id(service_id)

        if service.is_active:
            raise ValidationError("Service is already active")

        service.activate()

        service = self.repository.update(service)

        self.db.commit()

        return service

    def deactivate(self, service_id: UUID) -> Service:
        service = self.get_by_id(service_id)

        if not service.is_active:
            raise ValidationError("Service is already inactive")

        service.deactivate()

        service = self.repository.update(service)

        self.db.commit()

        return service
