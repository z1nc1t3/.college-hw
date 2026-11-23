import json
import os
import signal
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlsplit

ITEMS = [
    {"id": 1, "title": "Основы командной строки", "topic": "linux"},
    {"id": 2, "title": "Навигация в терминале", "topic": "linux"},
    {"id": 3, "title": "Управление правами доступа к файлам", "topic": "linux"},
    {"id": 4, "title": "Введение в контейнеризацию и Podman", "topic": "podman"},
    {"id": 5, "title": "Сборка образов контейнеров", "topic": "podman"},
    {"id": 6, "title": "Создание REST API на Python", "topic": "python"},
    {"id": 7, "title": "Работа с сетью в Podman", "topic": "podman"},
]

class CatalogHandler(BaseHTTPRequestHandler):
    def _send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlsplit(self.path)

        if parsed.path == "/health":
            self._send_json({"status": "ok"}, status=200)

        elif parsed.path == "/api/items":
            params = parse_qs(parsed.query)
            if "topic" in params:
                topic = params["topic"][0]
                filtered_items = [item for item in ITEMS if item.get("topic") == topic]
            else:
                filtered_items = ITEMS
            self._send_json({"items": filtered_items}, status=200)

        elif parsed.path == "/api/summary":
            by_topic = {}
            for item in ITEMS:
                topic = item.get("topic")
                by_topic[topic] = by_topic.get(topic, 0) + 1
            summary = {
                "total": len(ITEMS),
                "by_topic": by_topic,
            }
            self._send_json(summary, status=200)

        else:
            self._send_json({"error": "Not Found"}, status=404)

def run_server(host="0.0.0.0", port=8000):
    server = HTTPServer((host, port), CatalogHandler)

    def shutdown_handler(signum, frame):
        sys.exit(0)

    signal.signal(signal.SIGTERM, shutdown_handler)
    signal.signal(signal.SIGINT, shutdown_handler)

    print(f"Server started on http://{host}:{port}")
    try:
        server.serve_forever()
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        server.server_close()

if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else int(os.environ.get("PORT", 8000))
    host = os.environ.get("HOST", "0.0.0.0")
    run_server(host=host, port=port)
