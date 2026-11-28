# Homework 2026-11-23 - details

## How to launch

### 1. Start server
```bash
python app.py
```

### 1.1. Start with custom host and port
```bash
python app.py --host 127.0.0.1 --port 8000
```

---

## HTTP-responses

### 1. `GET /health`

**Request:**
```bash
curl -i "http://127.0.0.1:8000/health"
```
**Response:**
```http
HTTP/1.0 200 OK
Server: BaseHTTP Python/3.14.10
Date: Sat, 28 Nov 2026 15:39:00 GMT
Content-Type: application/json
Content-Length: 17

{"status": "ok"}
```

### 2. `GET /api/items`

**Request:**
```bash
curl -i "http://127.0.0.1:8000/api/items"
```
**Response:**
```http
HTTP/1.0 200 OK
Server: BaseHTTP Python/3.14.10
Date: Sat, 28 Nov 2026 15:39:00 GMT
Content-Type: application/json
Content-Length: 308

{"items": [{"id": 3, "title": "Какой-то предмет", "topic": "nothing"}, {"id": 4, "title": "Какой-то предмет", "topic": "nothing"}, {"id": 5, "title": "Какой-то предмет", "topic": "unknown"}, {"id": 6, "title": "Какой-то предмет", "topic": "unknown"}]}
```

### 3. `POST /api/items`

**Request:**
```bash
curl -i -X POST "http://127.0.0.1:8000/api/items" \
  -H "Content-Type: application/json" \
  -d '{"title": "Новая тема", "topic": "python"}'
```
**Response:**
```http
HTTP/1.0 200 OK
Server: BaseHTTP Python/3.14.10
Date: Sat, 28 Nov 2026 15:39:00 GMT
Content-Type: application/json
Content-Length: 17

{"status": "ok"}
```

**Validation error response (e.g. empty `title` or `topic`):**
```bash
curl -i -X POST "http://127.0.0.1:8000/api/items" \
  -H "Content-Type: application/json" \
  -d '{"title": "", "topic": ""}'
```
```http
HTTP/1.0 400 Bad Request
Server: BaseHTTP Python/3.14.10
Date: Sat, 28 Nov 2026 15:39:00 GMT
Content-Type: application/json
Content-Length: 41

{"error": "something must be not empty"}
```

### 4. Unknown route (e.g. `GET /unknown`)

**Request:**
```bash
curl -i "http://127.0.0.1:8000/unknown"
```
**Response:**
```http
HTTP/1.0 404 Not Found
Server: BaseHTTP Python/3.14.10
Date: Sat, 28 Nov 2026 15:39:00 GMT
Content-Type: application/json
Content-Length: 23

{"error": "not found"}
```
