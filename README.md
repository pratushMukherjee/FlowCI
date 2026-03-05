# FlowCI

Full-stack cloud-native CI/CD pipeline management platform with AI-powered build failure analysis.

## Architecture

```
React + TypeScript (Vite)  →  FastAPI + SQLAlchemy  →  PostgreSQL + Redis
         ↓                          ↓
    Pipeline Dashboard         AI Analyzer (rule-based + OpenAI fallback)
    Build Log Viewer           Pipeline Execution Engine
    AI Insights Panel          Redis Cache Layer
```

## Tech Stack

- **Frontend**: React 18, TypeScript, Vite
- **Backend**: FastAPI, SQLAlchemy ORM, Pydantic
- **Database**: PostgreSQL (prod) / SQLite (dev), Redis caching
- **AI**: Rule-based pattern matching with OpenAI GPT fallback
- **Infrastructure**: Docker, Kubernetes, GitHub Actions CI/CD

## Quick Start

```bash
# Local development
bash scripts/setup.sh
uvicorn backend.main:app --reload    # API on :8000
cd frontend && npm run dev           # UI on :5173

# Docker
docker compose up --build            # API :8000, UI :3000

# Seed demo data
bash scripts/seed.sh
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/pipelines` | Create pipeline |
| GET | `/api/v1/pipelines` | List pipelines |
| GET | `/api/v1/pipelines/{id}` | Get pipeline |
| PATCH | `/api/v1/pipelines/{id}` | Update pipeline |
| DELETE | `/api/v1/pipelines/{id}` | Delete pipeline |
| POST | `/api/v1/pipelines/{id}/runs` | Trigger build |
| GET | `/api/v1/pipelines/{id}/runs` | List runs |
| GET | `/api/v1/runs/{id}` | Get run details |
| POST | `/api/v1/runs/{id}/cancel` | Cancel run |
| POST | `/api/v1/ai/analyze` | Analyze build failure |
| POST | `/api/v1/ai/optimize` | Get optimization tips |
| GET | `/health` | Health check |

## Testing

```bash
pytest tests/ -v
```

34 tests covering pipeline CRUD, build runs, AI analysis, and Redis caching.

## Kubernetes

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/secrets.yaml
kubectl apply -f k8s/postgres.yaml
kubectl apply -f k8s/redis.yaml
kubectl apply -f k8s/backend.yaml
kubectl apply -f k8s/frontend.yaml
```

## Project Structure

```
FlowCI/
├── backend/
│   ├── main.py              # FastAPI app entry
│   ├── database.py          # SQLAlchemy engine
│   ├── models.py            # ORM models
│   ├── schemas.py           # Pydantic schemas
│   ├── routes/
│   │   ├── pipelines.py     # Pipeline CRUD
│   │   ├── runs.py          # Build run management
│   │   └── ai.py            # AI analysis endpoints
│   └── services/
│       ├── runner.py         # Pipeline execution engine
│       ├── cache.py          # Redis cache service
│       └── ai_analyzer.py   # AI failure analysis
├── frontend/
│   └── src/
│       ├── App.tsx           # Main layout
│       ├── components/       # React components
│       ├── services/api.ts   # Typed API client
│       └── types/index.ts    # TypeScript interfaces
├── k8s/                      # Kubernetes manifests
├── .github/workflows/        # GitHub Actions CI/CD
├── docker-compose.yml
└── tests/                    # 34 pytest tests
```
