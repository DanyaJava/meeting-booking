from dataclasses import dataclass


@dataclass(frozen=True)
class Room:
    rate: int
    capacity: int


@dataclass
class Booking:
    id: str
    name: str
    room: str
    day: str
    start: int
    hours: int
    guests: int
    price: int
    status: str
