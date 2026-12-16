from datetime import date
from typing import Any

from booking.constants import CLOSE, OPEN, ROOMS


def validate(data: dict[str, Any]) -> tuple[str, str, str, int, int, int]:
    name = data.get("name", "")
    room = data.get("room")
    day = data.get("day")
    start = data.get("start")
    hours = data.get("hours")
    guests = data.get("guests")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Укажите имя")
    try:
        date.fromisoformat(day)
    except (ValueError, TypeError) as exc:
        raise ValueError("Некорректная дата") from exc
    if any(type(x) is not int for x in (start, hours, guests)):
        raise ValueError("Введите целые числа")
    if start < OPEN or hours < 1 or start + hours > CLOSE:
        raise ValueError("Время вне рабочего дня")
    if room not in ROOMS:
        raise ValueError("Неизвестная комната")
    if not 1 <= guests <= ROOMS[room].capacity:
        raise ValueError("Недопустимое число участников")
    return name.strip(), room, day, start, hours, guests
