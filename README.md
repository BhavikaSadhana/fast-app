# FastAPI + Placeholder Frontend (minimal)
This archive contains:
- backend/: FastAPI backend (register/login/dashboard) with Dockerfile
- frontend/: Static placeholder frontend (HTML+JS) served by nginx with Dockerfile
- docker-compose.yml to run both services locally
- helm/: Simple Helm chart skeleton for Kubernetes deployment

## Run locally with docker-compose
1. Build and start:
   docker-compose up --build
2. Backend: http://localhost:8000
   - POST /register  { "username":"u", "password":"p" }
   - POST /login     { "username":"u", "password":"p" }
   - GET /dashboard  (Authorization: Bearer token-<username>)
3. Frontend UI: http://localhost:4200 (served by nginx)
