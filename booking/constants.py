from booking.models import Room

ROOMS = {
    "Small": Room(2000, 4),
    "Medium": Room(3500, 8),
    "Large": Room(5000, 12),
    "Board": Room(8000, 20),
}
OPEN = 9
CLOSE = 18
DISCOUNT_HOURS = 4
DISCOUNT_PERCENT = 90
ACTIVE = "active"
CANCELLED = "cancelled"
