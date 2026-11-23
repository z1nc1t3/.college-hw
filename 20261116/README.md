# Homework 2026-11-16 - details

## How to launch

### 1. Build Container
```bash
podman build --pull=never -t localhost/lab-api:v2 .
```

### 2. Launch Container
```bash
podman run -d --name lab-api-v2 -p 127.0.0.1:8102:8000 localhost/lab-api:v2
```

### 3. Stop Container
```bash
podman stop lab-api-v2
```

### 4. Re-launch Container
```bash
podman start lab-api-v2
```

---

## HTTP-reponses

### 1. `GET /api/items?topic=podman`
**Request:**
```bash
curl -i "http://127.0.0.1:8102/api/items?topic=podman"
```
**Response:**
```http
HTTP/1.0 200 OK
Server: BaseHTTP Python/3.15.2
Date: Mon, 23 Nov 2026 06:23:39 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 332

{"items": [{"id": 4, "title": "Введение в контейнеризацию и Podman", "topic": "podman"}, {"id": 5, "title": "Сборка образов контейнеров", "topic": "podman"}, {"id": 7, "title": "Работа с сетью в Podman", "topic": "podman"}]}
```

### 2. `GET /api/items?topic=unknown`
**Request:**
```bash
curl -i "http://127.0.0.1:8102/api/items?topic=unknown"
```
**Response:**
```http
HTTP/1.0 200 OK
Server: BaseHTTP Python/3.15.2
Date: Mon, 23 Nov 2026 06:23:39 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 13

{"items": []}
```

### 3. `GET /api/summary`
**Request:**
```bash
curl -i "http://127.0.0.1:8102/api/summary"
```
**Response:**
```http
HTTP/1.0 200 OK
Server: BaseHTTP Python/3.15.2
Date: Mon, 23 Nov 2026 06:23:39 GMT
Content-Type: application/json; charset=utf-8
Content-Length: 64

{"total": 7, "by_topic": {"linux": 3, "podman": 3, "python": 1}}
```