# Homework 2026-11-11 - details

## How to launch

### First launch
```bash
podman run -d --name lab-site -p 127.0.0.1:8181:80 localhost/lab-site:v1

podman run -d --name lab-site-v2 -p 127.0.0.1:8182:80 localhost/lab-site:v2
```

### Re-launch
```bash
podman start lab-site lab-site

podman start lab-site lab-site-v2
```

### Shutdown
```bash
podman stop lab-site lab-site-v2
```