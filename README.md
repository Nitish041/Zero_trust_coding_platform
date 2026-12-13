# Zero Trust Coding Platform

**Collaborative code review with role-scoped access, code abstraction, anomaly analysis, and optional tamper-evident version anchoring.**

Zero Trust Coding Platform is a web application for owners and collaborators to exchange source code through project membership and approval workflows. Its current implementation applies identity checks to protected API requests and role checks to selected operations; it is an application prototype, not a complete enterprise Zero Trust security solution.

[![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)](https://react.dev/)
[![Node.js](https://img.shields.io/badge/Node.js-Express-339933?logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![MongoDB](https://img.shields.io/badge/MongoDB-7-47A248?logo=mongodb&logoColor=white)](https://www.mongodb.com/)
[![FastAPI](https://img.shields.io/badge/AI_API-FastAPI-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-not_specified-lightgrey)](#license)

## Contents

- [Overview](#overview)
- [Implemented capabilities](#implemented-capabilities)
- [Technology stack](#technology-stack)
- [Architecture](#architecture)
- [Repository layout](#repository-layout)
- [Setup](#setup)
- [Environment variables](#environment-variables)
- [Screenshots](#screenshots)
- [API reference](#api-reference)
- [Security notes](#security-notes)
- [Usage](#usage)
- [Testing](#testing)
- [Planned work](#planned-work)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

## Overview

The application provides owner and collaborator views for organizing projects, inviting collaborators, submitting code, analyzing Python code, and requesting owner approval. Source is stored in MongoDB along with a SHA-256 digest. An optional Sepolia contract can record a project identifier and code digest on-chain; the blockchain integration is not required for normal operation.

The AI service currently abstracts and reconstructs Python identifiers and scores Python submissions for anomalous code-flow patterns. Other language values pass through without Python analysis. These outputs are review signals, not proof that code is safe or malicious.

## Implemented capabilities

- **Accounts and roles:** registration and login for `owner` and `collaborator` accounts. Passwords are hashed with bcryptjs; successful authentication returns a signed JWT.
- **Projects and invitations:** owners create projects and invite collaborator accounts. Collaborators can list and accept or reject pending invitations. Project listings are scoped by role and membership.
- **Code workflow:** authenticated users can submit code as text or upload a file (2 MiB maximum). The API stores submissions and a SHA-256 source digest in MongoDB.
- **Python logic abstraction:** the FastAPI service replaces selected function and variable identifiers with abstract labels and returns mapping data. Reconstruction is available for submitted abstracted code.
- **Anomaly scoring:** Python submissions are evaluated by the packaged detector when the model loads, otherwise by a fit-on-samples fallback. Non-Python languages receive a neutral result. The score is an indicator, not a security verdict.
- **Approval workflow:** collaborators submit changes to a selected approver; owners can approve or reject pending requests. Rejections select a previous approved or owner-uploaded version as the active fallback in the response.
- **Optional Sepolia anchoring:** the frontend can use MetaMask and `ethers` to store a SHA-256 digest and project ID using the audit contract. The backend can persist the returned transaction hash. Configure a deployed contract address to enable this path.
- **Basic HTTP protections:** Express uses Helmet, JSON request size is limited to 2 MiB, and a central error handler returns JSON errors.

## Technology stack

| Area | Technologies |
| --- | --- |
| Frontend | React 18, Vite, React Router, Monaco Editor, Axios |
| API | Node.js, Express, Mongoose |
| AI service | Python, FastAPI, Pydantic, NumPy, scikit-learn |
| Persistence | MongoDB 7 |
| Identity and security libraries | bcryptjs, JSON Web Tokens, Helmet |
| Optional audit trail | Solidity, Hardhat, ethers 6, MetaMask, Sepolia |
| Development | npm workspaces, concurrently, nodemon, Uvicorn, Docker Compose |

## Architecture

```mermaid
flowchart LR
  Browser[React and Vite UI] -->|Bearer JWT, JSON or multipart| API[Express API]
  Browser -. optional digest transaction .-> Wallet[MetaMask]
  Wallet -. Sepolia transaction .-> Contract[CodeAuditRegistry]
  API -->|Mongoose| DB[(MongoDB)]
  API -->|HTTP analysis requests| AI[FastAPI AI service]
  API -. saves transaction hash .-> DB
```

The browser authenticates through the Express API and sends the returned JWT on protected calls. Express applies authentication middleware and, on selected routes, role middleware; project and invitation services apply additional ownership or membership checks. Code uploads call the AI service for abstraction; submission calls it for anomaly detection. The optional wallet flow writes a digest to Sepolia from the browser and sends the transaction hash to the API for storage.

## Repository layout

```text
.
├── ai-services/              FastAPI app, abstraction and anomaly engines, model artifacts
├── backend/
│   └── src/                  Express server, routes, controllers, services, models, middleware
├── blockchain/               Hardhat configuration, deployment script and contract copy
├── contracts/                Audit registry source and contract notes
├── database/mongo/init/      Optional Mongo initialization scripts (if supplied)
├── deploy/                   Deployment-related files
├── docs/                     Project documentation
├── frontend/
│   ├── public/                Static assets, including landing hero image
│   └── src/                   React pages, components, context and API clients
├── scripts/                  Utility scripts
├── shared/                   Shared API schema and type definitions
├── .env.example               Root environment template
├── docker-compose.yml         Local MongoDB service
└── package.json               npm workspace and combined dev scripts
```

## Setup

### Prerequisites

- Node.js and npm (a Node release compatible with the installed Vite version)
- Python 3.10 or newer recommended
- Docker Desktop for the included MongoDB service, or a separate MongoDB 7 instance
- MetaMask and Sepolia testnet access only if using on-chain anchoring

### Install and configure

```powershell
git clone https://github.com/Nitish041/Zero_trust_coding_platform.git
cd Zero_trust_coding_platform
npm install
Copy-Item .env.example .env
```

Edit `.env` and replace `JWT_SECRET` with a long random value. Start MongoDB:

```powershell
docker compose up -d mongo
```

Install the AI service dependencies in a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ai-services/requirements.txt
```

Run each service in its own terminal from the repository root. Start the AI service first because code upload and submission request it:

```powershell
uvicorn app.main:app --reload --port 8000 --app-dir ai-services
```

```powershell
npm run dev:backend
```

```powershell
npm run dev:frontend
```

The frontend is served by Vite (normally `http://localhost:5173`), the API listens on port `5000`, and the AI service listens on port `8000`. The backend connects to MongoDB before it starts listening. `npm run dev` can start frontend and backend together, but does not start MongoDB or FastAPI.

### Optional blockchain setup

See [`blockchain/README.md`](blockchain/README.md) for Hardhat deployment instructions. Configure `VITE_AUDIT_CONTRACT_ADDRESS` in `frontend/.env` with the deployed contract address and restart Vite. The blockchain workflow requires a Sepolia-configured MetaMask wallet. Leave the value blank to disable anchoring.

## Environment variables

Copy the safe template at [`.env.example`](.env.example) to `.env`. Never commit `.env`, wallet private keys, RPC credentials, or production secrets.

| Variable | Used by | Purpose | Default in template |
| --- | --- | --- | --- |
| `NODE_ENV` | Backend | Runtime mode | `development` |
| `PORT` | Backend | Express listening port | `5000` |
| `MONGO_URI` | Backend | MongoDB connection URI | Local `collab_code` database |
| `JWT_SECRET` | Backend | Signs and verifies session tokens; replace before use | Placeholder only |
| `JWT_EXPIRES_IN` | Backend | JWT lifetime | `1d` |
| `PYTHON_AI_SERVICE_URL` | Backend | Base URL for FastAPI requests | `http://localhost:8000` |
| `UPLOAD_DIR` | Backend | File upload destination | `uploads` |
| `ANOMALY_MODEL_PATH` | AI service | Optional model path; defaults to packaged detector | Packaged model default |
| `VITE_API_BASE_URL` | Frontend | Express API base URL | `http://localhost:5000/api` |
| `VITE_AUDIT_CONTRACT_ADDRESS` | Frontend | Optional deployed audit contract | Empty (disabled) |

The `AI_SERVICE_PORT` and `MODEL_PATH` entries that appeared in older templates are not read by the current service code. Uvicorn's port is selected by its command line; the service reads `ANOMALY_MODEL_PATH`.

## Screenshots

The repository currently includes a landing-page hero asset at [`frontend/public/landing-hero-code-audit.png`](frontend/public/landing-hero-code-audit.png), but no verified application screenshots. Add screenshots after capturing the running interface, for example under `docs/screenshots/`, and link them here:

```md
![Landing page](docs/screenshots/landing-page.png)
```

## API reference

All routes below are served by the Express API (default base URL `http://localhost:5000/api`). Protected endpoints require `Authorization: Bearer <token>`. Registration and login are public. JSON response examples are representative; database identifiers and analysis values vary.

| Method | Route | Authentication / role | Purpose |
| --- | --- | --- | --- |
| `POST` | `/auth/register` | Public | Create account; body: `{ "name", "email", "password", "role": "owner"\|"collaborator" }` |
| `POST` | `/auth/login` | Public | Authenticate; body: `{ "email", "password" }` |
| `GET` | `/auth/collaborators` | Bearer token | List collaborator accounts |
| `GET` | `/projects` | Bearer token | List projects visible to the user |
| `POST` | `/projects` | Owner | Create project; body: `{ "name", "description" }` |
| `POST` | `/projects/:projectId/collaborators` | Owner | Invite collaborator; body: `{ "collaboratorId" }` |
| `GET` | `/invitations` | Collaborator | List pending invitations |
| `PATCH` | `/invitations/:invitationId` | Collaborator | Respond with `{ "status": "accepted" }` or `rejected` |
| `POST` | `/upload-code` | Bearer token | Upload source text or multipart file; requires `projectId` |
| `GET` | `/abstracted-code?projectId=...` | Bearer token | Read latest project's abstracted code and mapping |
| `PATCH` | `/code-files/:codeFileId/blockchain` | Bearer token plus project membership | Record `{ "transactionHash": "0x…" }` |
| `POST` | `/submit-code` | Bearer token | Submit `{ "codeFileId", "approverId", "notes", "editedCode"? }` |
| `GET` | `/anomaly-result?projectId=...` | Bearer token | Get latest code analysis result |
| `GET` | `/latest-submission?projectId=...` | Bearer token | Get latest submitted code and status |
| `POST` | `/approve` | Owner | Decide `{ "codeFileId", "status": "approved"\|"rejected", "notes"? }` |

Example login response:

```json
{
  "token": "<signed-jwt>",
  "user": { "id": "<user-id>", "name": "A User", "email": "user@example.com", "role": "owner" }
}
```

Upload accepts JSON containing `projectId`, `code`, and optional `filename`/`language`, or multipart form data with `projectId` and file field `sourceCodeFile`. File uploads are limited to 2 MiB. Validation and error responses generally use `{ "message": "..." }`.

## Security notes

The current code implements a subset of Zero Trust ideas: endpoints verify signed identity tokens on protected routes, selected actions require an owner or collaborator role, project operations check ownership or membership, and invitation responses are limited to the intended invitee. Passwords are stored as bcrypt hashes, uploads have a size cap, Express enables Helmet, and JSON bodies are limited to 2 MiB. Code digests can be anchored on Sepolia as an integrity reference.

These controls are incomplete. Registration accepts a caller-selected role; JWTs are held by the frontend application; CORS currently allows the default broad policy; upload file types are not restricted; and some code routes verify authentication without consistently checking project membership. There is no rate limiting, MFA, token refresh/revocation, comprehensive schema validation, or security test suite evidenced in the repository. Do not expose this prototype to untrusted users or treat its anomaly results as a malware scanner.

## Usage

1. Start MongoDB, FastAPI, Express, and Vite as described in [Setup](#setup).
2. Register an account with the `owner` role and sign in.
3. Create a project and invite a registered collaborator by account ID.
4. Sign in as the collaborator, accept the invitation, and upload code or enter source text.
5. Review the generated abstraction and submit the edited code for owner approval.
6. As the owner, approve or reject the pending submission.
7. Optionally configure the audit contract, connect MetaMask on Sepolia, and anchor a code digest.

## Testing

No automated backend, frontend, or AI service test suite was found in the inspected project files. Available package scripts include:

```powershell
npm run lint --workspace frontend
npm run lint --workspace backend
npm run build --workspace frontend
```

The backend lint script is currently a placeholder that prints `Add ESLint config`; it is not a substantive lint check. The AI directory includes model evaluation and report-generation scripts, but they are research/evaluation utilities rather than a conventional automated test suite. These commands are listed as available checks and have not been represented as passing.

## Planned work

- Enforce project membership consistently across code read, upload, submission, and approval operations.
- Restrict account role assignment and add comprehensive request validation, rate limiting, and authentication lifecycle controls.
- Add automated unit and integration tests, API contract documentation, and CI checks.
- Add upload content/type validation, safer storage lifecycle, and production deployment guidance.
- Clarify model evaluation, supported language scope, and operational monitoring for AI service responses.
- Add verified UI screenshots and a project license.

## Contributing

Contributions are welcome. Open an issue to discuss larger changes, then submit a focused pull request with a clear description and manual verification steps. Keep credentials out of commits, update documentation when behavior or configuration changes, and add automated coverage when introducing test infrastructure. Before submitting, run the relevant frontend lint/build checks and describe any checks you could not run.

## License

No root license file is currently present, so the repository has no clearly declared open-source license. Until a license is added, reuse and redistribution permissions are not granted by this README. Add a `LICENSE` file with the license selected by the project maintainer before inviting external reuse.

## Author

**Nitish Naik** · [GitHub](https://github.com/Nitish041)
