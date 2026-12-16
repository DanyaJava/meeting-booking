import json
from collections.abc import Callable
from http.server import BaseHTTPRequestHandler
from pathlib import Path
from typing import Any, ClassVar


class Handler(BaseHTTPRequestHandler):
    actions: ClassVar[dict[str, Callable[..., Any]]]
    list_rows: ClassVar[Callable[[], list[dict[str, Any]]]]

    def reply(self, data: Any, status: int = 200) -> None:
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(data, ensure_ascii=False).encode())

    def do_GET(self) -> None:
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write((Path(__file__).parents[1] / "index.html").read_bytes())
        elif self.path == "/api/bookings":
            self.reply(self.list_rows())
        else:
            self.reply({"error": "Not found"}, 404)

    def do_POST(self) -> None:
        try:
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            action = self.actions.get(self.path)
            if action is None:
                self.reply({"error": "Not found"}, 404)
                return
            self.reply(action(data), 201 if self.path == "/api/bookings" else 200)
        except (ValueError, TypeError, KeyError, AttributeError) as exc:
            self.reply({"error": str(exc)}, 400)
