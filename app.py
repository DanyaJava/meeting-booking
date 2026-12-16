import os
from dataclasses import asdict
from http.server import HTTPServer
from typing import Any

from booking.repository import Repository
from booking.service import BookingService
from booking.web import Handler

FILE = os.environ.get("BOOKINGS_FILE", "bookings.json")


def create(data: dict[str, Any]) -> dict[str, Any]:
    return asdict(BookingService(Repository(FILE)).create(data))


def cancel(booking_id: str) -> dict[str, Any]:
    return asdict(BookingService(Repository(FILE)).cancel(booking_id))


def load() -> list[dict[str, Any]]:
    return [asdict(row) for row in Repository(FILE).load()]


def main() -> None:
    Handler.actions = {
        "/api/bookings": create,
        "/api/cancel": lambda d: cancel(d.get("id")),
    }
    Handler.list_rows = staticmethod(load)
    HTTPServer(
        ("127.0.0.1", int(os.environ.get("PORT", "8000"))), Handler
    ).serve_forever()


if __name__ == "__main__":
    main()
