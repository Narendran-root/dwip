# Dark Web Intelligence Platform (DWIP)

DWIP is an analyst-facing intelligence prototype for authorized cyber-threat and OSINT workflows. It accepts intelligence text, cleans and anonymizes it, scores it through a local Hugging Face classifier, stores the result, creates alerts above a configured threshold, and can project entities and threat actors into Neo4j.

## Components

- `backend/`: FastAPI, PostgreSQL, Alembic, Celery/Redis scaffolding, Neo4j integration, JWT/RBAC, and model-serving adapter.
- `frontend/`: Flutter desktop/web analyst dashboard.
- `bert_cti_darkweb_filter/`: local model artifacts. The weights are intentionally ignored by Git because they are large; publish them with Git LFS or provide a download link and configure `HF_THREAT_MODEL_PATH`.

## Local startup

Start Docker Desktop, then run:

```powershell
cd backend
Copy-Item config/.env.example config/.env
docker compose up -d postgres redis neo4j
.venv/Scripts/python.exe -m alembic upgrade head
.venv/Scripts/python.exe -m uvicorn app.main:app --reload
```

In another terminal:

```powershell
cd frontend
flutter pub get
flutter run --dart-define=DWIP_API_BASE_URL=http://localhost:8000/api/v1
```

For Android emulators use `http://10.0.2.2:8000/api/v1` as the API URL.

## Authentication

Self-registration creates analysts only. To create the initial administrator, set `BOOTSTRAP_ADMIN_EMAIL` and `BOOTSTRAP_ADMIN_PASSWORD` in `backend/config/.env`, start the API once, then remove the password from that file. Login returns a bearer token; active users can call `GET /api/v1/auth/me`. Analysts can create and process intelligence, threats, cases, alerts, and actor projections. Viewers can only read. Administrators can manage users and audit events.

## Verification

```powershell
cd backend
.venv/Scripts/python.exe -m pip install -r requirements-dev.txt
.venv/Scripts/python.exe -m pytest tests -q

cd ../frontend
flutter analyze
flutter test
```

## Important scope note

This repository is an academic/research prototype. It must be used only with authorized sources and approved collection policies. A real operational deployment still requires penetration testing, secrets management, formal audit controls, monitored backups, observability, model evaluation, legal review, and a controlled ingestion allow-list.
