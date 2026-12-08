from __future__ import annotations

import json
import mimetypes
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from academy_tools import ProgressStore
from catalog import SpringCatalog, TRACKS
from updates import update_checker

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"


class SpringServer(ThreadingHTTPServer):
    def __init__(self, address: tuple[str, int]) -> None:
        super().__init__(address, SpringHandler)
        self.catalog = SpringCatalog()
        self.progress = ProgressStore(ROOT)
        self.updates = update_checker(ROOT)


class SpringHandler(BaseHTTPRequestHandler):
    server: SpringServer

    def log_message(self, format: str, *args: Any) -> None:
        print(f"{self.client_address[0]} - {format % args}")

    def json_response(self, status: int, value: Any) -> None:
        body = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path == "/api/catalog":
            self.json_response(200, {"tracks": TRACKS, "topics": [t.to_dict() for t in self.server.catalog.all_topics]})
            return
        if path == "/api/progress":
            self.json_response(200, self.server.progress.load())
            return
        if path == "/api/latest-updates":
            self.json_response(200, self.server.updates.snapshot())
            return
        if path in {"/", "/index.html"}:
            self.file(STATIC / "index.html")
            return
        if path.startswith("/static/"):
            candidate = (STATIC / path.removeprefix("/static/")).resolve()
            try:
                candidate.relative_to(STATIC.resolve())
            except ValueError:
                self.send_error(403)
                return
            self.file(candidate)
            return
        self.send_error(404)

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        length = int(self.headers.get("Content-Length", "0"))
        if length > 100_000:
            self.json_response(413, {"error": "Request too large"})
            return
        body = json.loads(self.rfile.read(length) or b"{}")
        if path in {"/api/studied", "/api/reviewed"}:
            track = str(body.get("track", ""))
            topic_id = str(body.get("topicId", ""))
            try:
                self.server.catalog.get(track, topic_id)
            except KeyError:
                self.json_response(404, {"error": "Unknown topic"})
                return
            if path == "/api/studied":
                self.json_response(200, self.server.progress.mark_studied(track, topic_id))
            else:
                self.json_response(200, self.server.progress.mark_reviewed(track, topic_id, int(body.get("rating", 3))))
            return
        if path == "/api/latest-updates/refresh":
            self.json_response(200, self.server.updates.check())
            return
        if path == "/api/quit":
            self.json_response(200, {"ok": True})
            threading.Thread(target=self.server.shutdown, daemon=True).start()
            return
        self.send_error(404)

    def file(self, path: Path) -> None:
        if not path.is_file():
            self.send_error(404)
            return
        body = path.read_bytes()
        content_type = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", content_type + ("; charset=utf-8" if content_type.startswith("text/") else ""))
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)
