# Books API

A simple book management API built with FastAPI, following production-grade project structure.

## Project Structure

```
proj1/
├── app/
│   ├── main.py              # FastAPI entry point + router registration
│   ├── config.py            # AppConfig (pydantic-settings)
│   ├── middleware.py        # CORS configuration
│   ├── log.py               # Logging setup
│   ├── logging.yaml         # Logging configuration
│   ├── api/
│   │   ├── dependencies.py  # Dependency injection (singletons)
│   │   ├── lifespan.py      # Startup/shutdown lifecycle
│   │   ├── books/
│   │   │   ├── routers.py   # Book CRUD endpoints
│   │   │   └── models.py    # Request/response schemas
│   │   └── meta/
│   │       └── routers.py   # Health check
│   ├── core/
│   │   └── exceptions.py    # Domain errors + global handlers
│   └── db/
│       ├── protocol.py      # BookStoreProtocol (interface)
│       └── memory.py        # InMemoryBookStore (mock implementation)
├── tests/
│   ├── conftest.py          # Shared test fixtures
│   └── api/
│       ├── test_books.py    # Book endpoint tests
│       └── test_meta.py     # Health check tests
├── old/                     # Scratch/learning files
├── .github/workflows/ci.yml # CI pipeline (lint + test)
├── Dockerfile
├── .dockerignore
├── .pre-commit-config.yaml
├── .gitignore
├── .python-version
├── local.env.sample         # Environment variable template
├── pyproject.toml
├── uv.lock
└── README.md
```

## Setup

```bash
uv sync
cp local.env.sample local.env  # Configure environment variables
```

## Run (development)

```bash
uv run python app/main.py
# or with auto-reload
uv run uvicorn app.main:api --reload
```

API available at `http://localhost:3000/api/v1/`

## Run (Docker)

```bash
docker build -t books-api .
docker run -p 8000:8000 books-api
```

## Tests

```bash
uv run pytest -v
```

## Lint & Format

```bash
uv run ruff check app/ tests/        # Lint
uv run ruff check app/ tests/ --fix  # Lint + auto-fix
uv run ruff format app/ tests/       # Format
```

## Pre-commit Hooks

```bash
uv run pre-commit install             # Install (one-time)
uv run pre-commit run --all-files     # Run manually
```

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/v1/books` | List all books |
| GET | `/api/v1/books/{title}` | Get book by title |
| GET | `/api/v1/books/search/by-author?author=...` | Search by author |
| POST | `/api/v1/books` | Add a new book |
| GET | `/api/v1/meta/health` | Health check |

## Environment Variables

All variables are prefixed with `APP_`. See `local.env.sample` for defaults.

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_APP_TITLE` | Books API | OpenAPI title |
| `APP_API_ROUTER_PATH_PREFIX` | /api/v1 | API route prefix |
| `APP_HOST` | 0.0.0.0 | Server bind host |
| `APP_PORT` | 3000 | Server port |
| `APP_CORS_ALLOWED_ORIGINS` | ["*"] | Allowed CORS origins |
