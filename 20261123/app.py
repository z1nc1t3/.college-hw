import argparse
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

from storage import DB_PATH, add_item, init_db, list_items, update_item


def validate_item(data):
    """Validate and normalize item payload fields."""
    if not isinstance(data, dict):
        raise ValueError("Body must be a JSON object")
    title = data.get("title")
    topic = data.get("topic")
    if not isinstance(title, str) or not isinstance(topic, str):
        raise ValueError("title and topic must be strings")
    title = title.strip()
    topic = topic.strip()
    if not title or not topic:
        raise ValueError("title and topic must not be empty")
    return title, topic


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body = (json.dumps(data, ensure_ascii=False) + "\n").encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        if self.headers.get_content_type() != "application/json":
            raise ValueError("Content-Type must be application/json")
        try:
            size = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            raise ValueError("Invalid Content-Length") from None
        if not 0 < size <= 8192:
            raise ValueError("Body must contain 1 to 8192 bytes")
        raw = self.rfile.read(size)
        if len(raw) != size:
            raise ValueError("Incomplete body")
        try:
            return json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise ValueError("Invalid JSON") from None

    def database_error(self, error):
        self.log_error("Database error: %s", error)
        self.send_json(500, {"error": "database unavailable"})

    def do_GET(self):
        parts = urlsplit(self.path)
        if parts.path == "/health":
            self.send_json(200, {"status": "ok"})
            return
        if parts.path == "/api/items":
            topic = parse_qs(parts.query, keep_blank_values=True).get("topic", [None])[0]
            try:
                self.send_json(200, {"items": list_items(topic)})
            except sqlite3.Error as error:
                self.database_error(error)
            return
        self.send_json(404, {"error": "not found"})

    def do_POST(self):
        if urlsplit(self.path).path != "/api/items":
            self.send_json(404, {"error": "not found"})
            return
        try:
            title, topic = validate_item(self.read_json())
            item = add_item(title, topic)
        except ValueError as error:
            self.send_json(400, {"error": str(error)})
            return
        except sqlite3.Error as error:
            self.database_error(error)
            return
        self.send_json(200, item)

    def do_PUT(self):
        path = urlsplit(self.path).path
        if not path.startswith("/api/items/"):
            self.send_json(404, {"error": "not found"})
            return
        raw_id = path[len("/api/items/"):]
        if not raw_id or "/" in raw_id:
            self.send_json(404, {"error": "not found"})
            return
        try:
            item_id = int(raw_id)
        except ValueError:
            self.send_json(400, {"error": "id must be a positive integer"})
            return
        if item_id <= 0:
            self.send_json(400, {"error": "id must be a positive integer"})
            return
        try:
            title, topic = validate_item(self.read_json())
            item = update_item(item_id, title, topic)
        except ValueError as error:
            self.send_json(400, {"error": str(error)})
            return
        except sqlite3.Error as error:
            self.database_error(error)
            return
        if item is None:
            self.send_json(404, {"error": "not found"})
            return
        self.send_json(200, item)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    init_db()
    print(f"Database: {DB_PATH}", flush=True)
    with ThreadingHTTPServer((args.host, args.port), Handler) as server:
        print(f"Listening on {args.host}:{args.port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
