from fastapi import FastAPI

from app.catalog.services.router import router as service_router
from app.core.exception_handlers import register_exception_handlers
from app.identity.auth.router import router as auth_router
from app.identity.customers.router import router as customer_router
from app.identity.users.router import router as user_router
from app.scheduling.appointments.router import (
    router as appointment_router,
)
from app.scheduling.appointments.chatbot import router as chatbot_router
from app.scheduling.availability.router import router as availability_router
from app.scheduling.business_hours.router import router as business_hours_router

app = FastAPI(
    title="Barber App API",
    description="API para gerenciamento de barbearia.",
    version="0.1.0",
)


register_exception_handlers(app)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(appointment_router, prefix="/api/v1")
app.include_router(chatbot_router, prefix="/api/v1")
app.include_router(availability_router, prefix="/api/v1")
app.include_router(business_hours_router, prefix="/api/v1")
app.include_router(customer_router, prefix="/api/v1")
app.include_router(service_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
