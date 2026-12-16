from typing import Any
from uuid import uuid4

from booking.constants import ACTIVE, CANCELLED, DISCOUNT_HOURS, DISCOUNT_PERCENT, ROOMS
from booking.models import Booking
from booking.repository import Repository
from booking.validation import validate


def price_for(room: str, hours: int) -> int:
    price = ROOMS[room].rate * hours
    return price * DISCOUNT_PERCENT // 100 if hours >= DISCOUNT_HOURS else price


def overlaps(row: Booking, room: str, day: str, start: int, hours: int) -> bool:
    return (
        row.status == ACTIVE
        and row.room == room
        and row.day == day
        and start < row.start + row.hours
        and row.start < start + hours
    )


class BookingService:
    def __init__(self, repository: Repository) -> None:
        self.repository = repository

    def create(self, data: dict[str, Any]) -> Booking:
        name, room, day, start, hours, guests = validate(data)
        rows = self.repository.load()
        if any(overlaps(row, room, day, start, hours) for row in rows):
            raise ValueError("Комната уже занята")
        row = Booking(
            uuid4().hex,
            name,
            room,
            day,
            start,
            hours,
            guests,
            price_for(room, hours),
            ACTIVE,
        )
        rows.append(row)
        self.repository.save(rows)
        return row

    def cancel(self, booking_id: str) -> Booking:
        rows = self.repository.load()
        for row in rows:
            if row.id == booking_id:
                row.status = CANCELLED
                self.repository.save(rows)
                return row
        raise ValueError("Бронирование не найдено")
