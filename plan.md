# FlowCI - IBM Software Developer Co-Op Portfolio Project

## Project Overview
A full-stack AI-powered CI/CD pipeline dashboard and orchestrator. Features a React/TypeScript
frontend, Python FastAPI backend, PostgreSQL + Redis databases, and an AI agent that
analyzes build failures, suggests fixes, and optimizes pipeline configurations.

**Target Role:** IBM Software Developer Co-Op Fall 2026

---

## Architecture

```
FlowCI/
├── frontend/                          # React + TypeScript dashboard
│   ├── src/
│   │   ├── components/
│   │   │   ├── PipelineList.tsx       # Pipeline listing
│   │   │   ├── PipelineDetail.tsx     # Run history + logs
│   │   │   ├── BuildLog.tsx           # Real-time build log viewer
│   │   │   ├── AIInsights.tsx         # AI analysis panel
│   │   │   └── Navbar.tsx             # Navigation bar
│   │   ├── services/
│   │   │   └── api.ts                 # API client
│   │   ├── types/
│   │   │   └── index.ts              # TypeScript interfaces
│   │   ├── App.tsx
│   │   ├── App.css
│   │   └── main.tsx
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
├── backend/                           # Python FastAPI backend
│   ├── main.py                        # FastAPI application
│   ├── models.py                      # SQLAlchemy ORM models
│   ├── schemas.py                     # Pydantic schemas
│   ├── database.py                    # DB connection + session
│   ├── routes/
│   │   ├── pipelines.py              # Pipeline CRUD
│   │   ├── runs.py                   # Build run management
│   │   └── ai.py                     # AI analysis endpoints
│   ├── services/
│   │   ├── runner.py                 # Pipeline execution engine
│   │   ├── cache.py                  # Redis caching layer
│   │   └── ai_analyzer.py           # AI build failure analysis
│   ├── requirements.txt
│   └── alembic/                      # Database migrations
│       ├── env.py
│       └── versions/
│           └── 001_initial.py
├── tests/
│   ├── test_pipelines.py             # Pipeline API tests
│   ├── test_runs.py                  # Build run tests
│   ├── test_ai.py                    # AI analysis tests
│   ├── test_cache.py                 # Redis cache tests
│   └── conftest.py                   # Shared fixtures
├── .github/workflows/ci.yml          # GitHub Actions CI/CD
├── Dockerfile                         # Backend container
├── docker-compose.yml                 # Full stack
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
├── scripts/
│   ├── setup.sh
│   └── seed.sh                       # Seed database with sample data
└── README.md
```

---

## Phases & Commit Plan

### Phase 1: Backend Foundation — FastAPI + SQLAlchemy + PostgreSQL
**Skills:** Python, FastAPI, SQL, databases, ORM, REST APIs

- FastAPI application with SQLAlchemy models
- Pipeline CRUD: create, list, get, update, delete
- Build run management: trigger, status, logs
- Alembic database migration
- Pydantic request/response schemas
- **Commit:** "feat: FastAPI backend with pipeline management and PostgreSQL models"

### Phase 2: Redis Caching & Pipeline Execution Engine
**Skills:** NoSQL (Redis), caching, async, background tasks

- Redis caching layer for pipeline status and metrics
- Pipeline execution engine (simulated build stages)
- Build step state machine: queued -> running -> success/failed
- Cache invalidation on state changes
- **Commit:** "feat: Redis caching layer and pipeline execution engine"

### Phase 3: AI Build Failure Analyzer
**Skills:** AI/ML, OpenAI API, prompt engineering, automation

- AI service that analyzes build logs and error messages
- Root cause detection with fix suggestions
- Pipeline optimization recommendations
- Test flakiness detection
- **Commit:** "feat: AI-powered build failure analysis and optimization agent"

### Phase 4: React + TypeScript Frontend
**Skills:** React, TypeScript, frontend, UI components, responsive design

- Pipeline list with status indicators
- Pipeline detail view with run history
- Real-time build log viewer
- AI insights panel
- Responsive dashboard layout
- **Commit:** "feat: React TypeScript dashboard with pipeline management UI"

### Phase 5: API Client & TypeScript Types
**Skills:** TypeScript, API integration, type safety

- Typed API client for all backend endpoints
- TypeScript interfaces matching backend schemas
- Error handling and loading states
- **Commit:** "feat: typed API client and TypeScript interface definitions"

### Phase 6: Tests
**Skills:** Testing, pytest, test fixtures, code quality

- Pipeline CRUD tests
- Build run lifecycle tests
- AI analysis tests
- Redis cache tests
- **Commit:** "feat: comprehensive test suite for API, cache, and AI services"

### Phase 7: Docker + Kubernetes + CI/CD
**Skills:** Docker, Kubernetes, GitHub Actions, cloud-native

- Multi-service docker-compose (backend + frontend + PostgreSQL + Redis)
- Kubernetes deployment and service manifests
- GitHub Actions CI pipeline
- Database seed script
- **Commit:** "feat: Docker, Kubernetes, and GitHub Actions CI/CD pipeline"

### Phase 8: Documentation
**Skills:** Communication, technical writing

- README with architecture, setup, API docs
- **Commit:** "docs: comprehensive README with architecture and API documentation"

---

## Technologies Demonstrated

| Category | Technologies |
|----------|-------------|
| Frontend | React, TypeScript, Vite, CSS |
| Backend | Python, FastAPI, SQLAlchemy, Pydantic |
| Databases | PostgreSQL (relational), Redis (NoSQL/cache) |
| AI/ML | OpenAI API, prompt engineering, automated analysis |
| Containers | Docker, docker-compose, Kubernetes |
| CI/CD | GitHub Actions |
| Testing | pytest, React Testing Library |
| APIs | REST, typed clients, OpenAPI/Swagger |
| DevOps | Git, Agile, cloud-native architecture |

---

## Job Requirement Mapping

**Required:**
- Software development (Python, TypeScript) ✓
- Data structures, algorithms, debugging ✓
- Front-end (React) AND back-end (FastAPI) ✓
- Git version control ✓
- Cloud, containers, modern deployment ✓
- Problem solving, communication ✓

**Preferred:**
- Cloud services (Docker, K8s, cloud-native) ✓
- REST APIs and databases (PostgreSQL + Redis) ✓
- CI/CD pipelines (GitHub Actions) ✓
- AI/ML integration ✓
- Agile development ✓
