# Secure Collaborative Coding Platform (Scaffold)

## Stack
- Frontend: React + Monaco Editor (Vite)
- Backend: Node.js + Express
- AI services: Python + FastAPI
- Database: MongoDB

## Project Structure
```text
.
|-- frontend/
|   |-- public/
|   `-- src/
|       |-- components/         # Monaco editor and UI widgets
|       |-- context/            # Auth/session state
|       |-- hooks/              # Reusable frontend hooks
|       |-- pages/              # Login, dashboard, approvals
|       |-- services/           # API clients
|       `-- utils/
|-- backend/
|   |-- src/
|   |   |-- config/             # DB and env config
|   |   |-- controllers/        # Request handlers
|   |   |-- middleware/         # Auth, role, validation
|   |   |-- models/             # Mongoose schemas
|   |   |-- modules/
|   |   |   |-- codeUpload/     # Upload/storage pipeline
|   |   |   |-- logicAbstraction/
|   |   |   `-- approvalWorkflow/
|   |   |-- routes/
|   |   |-- services/           # Cross-module services
|   |   `-- utils/
|   `-- tests/
|-- ai-services/
|   |-- app/
|   |   |-- api/                # FastAPI route layer
|   |   |-- core/               # Config and app settings
|   |   |-- models/             # Serialized ML artifacts
|   |   |-- schemas/            # Request/response schemas
|   |   `-- services/
|   |       |-- anomaly_detection/
|   |       `-- logic_abstraction/
|   `-- tests/
|-- shared/
|   |-- contracts/              # JSON schemas / API contracts
|   `-- types/                  # Shared TS types
|-- database/mongo/init/        # Optional Mongo init scripts
|-- deploy/docker/              # Deployment manifests
|-- docs/api/                   # API documentation
|-- scripts/                    # Utility scripts
|-- docker-compose.yml
`-- .env.example
```

## Basic Setup Commands
```bash
# 1) Install root + workspace deps
npm install

# 2) Install Python deps (from project root)
python -m venv .venv
# Windows PowerShell:
.\\.venv\\Scripts\\Activate.ps1
pip install -r ai-services/requirements.txt

# 3) Start MongoDB
docker compose up -d mongo

# 4) Run backend and frontend together
npm run dev

# 5) Run AI service
uvicorn app.main:app --reload --port 8000 --app-dir ai-services
```

## Suggested next build steps
1. Add secure auth flow (hashing, JWT refresh, role-based guards).
2. Implement code upload persistence + file scanning.
3. Connect backend to AI routes for anomaly detection and logic abstraction.
4. Add approval workflow state transitions + audit log.
5. Add tests (unit + integration) and CI pipeline.