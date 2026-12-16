import json
from dataclasses import asdict
from pathlib import Path

from booking.models import Booking


class Repository:
    def __init__(self, path: str) -> None:
        self.path = Path(path)

    def load(self) -> list[Booking]:
        if not self.path.exists():
            return []
        return [Booking(**row) for row in json.loads(self.path.read_text("utf-8"))]

    def save(self, rows: list[Booking]) -> None:
        self.path.write_text(
            json.dumps([asdict(row) for row in rows], ensure_ascii=False), "utf-8"
        )
