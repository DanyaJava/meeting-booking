import os
from dataclasses import asdict
from typing import Any

from booking.repository import Repository
from booking.service import BookingService

FILE = os.environ.get("BOOKINGS_FILE", "bookings.json")


def create(data: dict[str, Any]) -> dict[str, Any]:
    return asdict(BookingService(Repository(FILE)).create(data))


def cancel(booking_id: str) -> dict[str, Any]:
    return asdict(BookingService(Repository(FILE)).cancel(booking_id))


def load() -> list[dict[str, Any]]:
    return [asdict(row) for row in Repository(FILE).load()]


def main() -> None:
    from vercel_app import app

    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "8000")))


if __name__ == "__main__":
    import sys

    sys.modules["app"] = sys.modules[__name__]
    main()
