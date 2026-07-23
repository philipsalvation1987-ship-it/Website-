# Nova Trust Bank

A production-grade digital banking platform built as a portfolio project. Nova Trust Bank
is a **fictional** financial institution — no real bank, brand, or trademark is represented.

## Stack

| Layer | Technology |
|---|---|
| Frontend | React 19, Vite, Tailwind CSS, React Router, Axios, Framer Motion, React Hook Form, Heroicons |
| Backend | Python, Django 5, Django REST Framework, PostgreSQL, JWT (SimpleJWT) |
| Infra | Docker, Docker Compose |
| Architecture | Clean Architecture, SOLID, REST |

## Monorepo layout

```
nova-trust-bank/
├── backend/            Django project (API)
├── frontend/            React application (SPA)
├── docs/                 Architecture & brand documentation
└── docker-compose.yml    Local orchestration (Postgres + API + Web)
```

See `docs/ARCHITECTURE.md` for the layering rules, brand system, and the module-by-module
build plan.

## Quick start (Docker)

```bash
cp .env.example .env
docker compose up --build
```

- API:      http://localhost:8000/api/v1/
- Frontend: http://localhost:5173
- Health:   http://localhost:8000/api/v1/health/

## Quick start (without Docker)

**Backend**
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements/development.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

**Frontend**
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

## Build status

- [x] Phase 1 — Project Architecture
- [ ] Phase 2 — Authentication
- [ ] Phase 3 — User Profile
- [ ] Phase 4 — Dashboard
- [ ] Phase 5 — Banking Features
- [ ] Phase 6 — Cards
- [ ] Phase 7 — Notifications
- [ ] Phase 8 — Support
- [ ] Phase 9 — Admin Panel
- [ ] Phase 10 — Security Hardening
