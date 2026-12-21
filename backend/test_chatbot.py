"""Run with docker compose exec -T backend python test_chatbot.py."""
import json
import secrets
import threading
import time
from datetime import datetime, time as clock, timedelta
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

import uvicorn
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.main import app
from app.core.config import settings
from app.database.base import Base
from app.database.engine import engine
from app.database.session import get_db
from app.catalog.services.model import Service
from app.scheduling.business_hours.model import BusinessHours
from app.scheduling.appointments.model import Appointment


def run():
    settings.CHATBOT_API_KEY = secrets.token_hex(32)
    day = datetime.now(ZoneInfo(settings.BUSINESS_TIMEZONE)).date() + timedelta(days=2)
    with engine.connect() as connection:
        # No public tables in search_path. Closing the connection rolls back DDL too.
        schema = "test_chatbot_" + secrets.token_hex(8)
        connection.exec_driver_sql(f"CREATE SCHEMA {schema}")
        connection.exec_driver_sql(f"SET LOCAL search_path TO {schema}")
        Base.metadata.create_all(connection)

        def database():
            with Session(connection, join_transaction_mode="create_savepoint",
                         expire_on_commit=False) as db:
                yield db

        with Session(connection, join_transaction_mode="create_savepoint") as db:
            db.add(Service(name="Corte", duration_minutes=30, price=35))
            db.add(BusinessHours(day_of_week=day.weekday(), opening_time=clock(9),
                                 closing_time=clock(12)))
            db.commit()
        app.dependency_overrides[get_db] = database
        server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=0, log_level="error"))
        thread = threading.Thread(target=server.run, daemon=True)
        thread.start()
        try:
            for _ in range(100):
                if server.started:
                    break
                time.sleep(0.05)
            assert server.started
            port = server.servers[0].sockets[0].getsockname()[1]
            check(port, day)
            assert connection.scalar(select(Appointment.source)) == "CHATBOT"
        finally:
            server.should_exit = True
            thread.join(timeout=5)
            app.dependency_overrides.pop(get_db)


def check(port, day):
    def call(path, data=None, expected=200, auth=True):
        headers = {"Content-Type": "application/json"}
        if data and auth:
            headers["X-Chatbot-Key"] = settings.CHATBOT_API_KEY
        body = json.dumps(data).encode() if data else None
        request = Request(f"http://127.0.0.1:{port}/api/v1/{path}", body, headers)
        try:
            response = urlopen(request, timeout=5)
        except HTTPError as error:
            response = error
        with response:
            result = json.load(response)
            assert response.status == expected, (path, response.status, result)
            return result

    bot = "chatbot/appointments/"
    contact = dict(email="teste@example.com", phone_number="+5583999999999")
    call(bot + "list", contact, 401, auth=False)
    service = call("services/")[0]["id"]
    slots = f"availability/?service_id={service}&date={day}"
    start = call(slots)["slots"][0]["start_at"]
    booking = dict(customer=dict(name="Teste", **contact), service_id=service, start_at=start)
    call(bot + "book", dict(booking, start_at=f"{day}T04:00:00-03:00"), 422)
    booked = call(bot + "book", booking, 201)
    assert booked["status"] == "SCHEDULED"
    assert start not in [slot["start_at"] for slot in call(slots)["slots"]]
    call(bot + "book", booking, 409)
    assert call(bot + "list", contact) == [booked]
    other = dict(contact, email="other@example.com")
    assert call(bot + "list", other) == []
    call(bot + "cancel", dict(other, start_at=start), 404)
    assert call(bot + "cancel", dict(contact, start_at=start))["status"] == "CANCELLED"
    assert call(bot + "list", contact) == []
    assert start in [slot["start_at"] for slot in call(slots)["slots"]]


if __name__ == "__main__":
    run()
    print("Chatbot OK")
