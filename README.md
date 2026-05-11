# Taniverse API

Backend REST API for Taniverse built with FastAPI and PostgreSQL.

## Tech Stack

- **FastAPI** — web framework
- **SQLAlchemy 2.0** — async ORM
- **asyncpg** — async PostgreSQL driver
- **Alembic** — database migrations
- **Pydantic v2** — data validation & settings
- **python-jose** — JWT authentication
- **passlib + bcrypt** — password hashing

## Project Structure

```
be-taniverse/
├── app/
│   ├── api/
│   │   ├── deps.py              # Shared dependencies (DB session, auth)
│   │   └── v1/
│   │       └── router.py        # Aggregator semua router per module
│   ├── core/
│   │   ├── config.py            # Settings dari .env
│   │   ├── security.py          # JWT & password utils
│   │   └── exceptions.py        # Custom HTTP exceptions
│   ├── db/
│   │   ├── base.py              # SQLAlchemy declarative base
│   │   ├── session.py           # Async engine & session factory
│   │   └── repository.py        # BaseRepository (shared semua module)
│   ├── services/                # Semua module fitur (modular/feature-based)
│   │   └── user/
│   │       ├── model.py         # SQLAlchemy model
│   │       ├── schema.py        # Pydantic schemas (request & response)
│   │       ├── repository.py    # Query layer khusus user
│   │       ├── service.py       # Business logic
│   │       └── router.py        # Endpoint auth & users
│   ├── utils/
│   │   └── response.py          # Helper format response (ok, paginated)
│   └── main.py                  # FastAPI app entrypoint
├── alembic/                     # Migration scripts
├── tests/
│   ├── integration/
│   └── unit/
├── .env                         # Environment variables lokal (tidak di-commit)
├── .env.example                 # Template environment variables
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── pyproject.toml
```

## Getting Started

### 1. Setup environment

```bash
cp .env.example .env
# Edit .env with your database credentials and secret key
```

### 2. Install dependencies

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # Linux/Mac
pip install -r requirements-dev.txt
```

### 3. Start PostgreSQL and run the app

**With Docker (recommended):**

```bash
docker-compose up -d
```

**Without Docker:**

```bash
# Make sure PostgreSQL is running, then:
uvicorn app.main:app --reload
```

### 4. Run migrations

```bash
alembic upgrade head
```

### 5. Open API docs

[http://localhost:8000/docs](http://localhost:8000/docs)

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | /health | Health check |
| POST | /api/v1/auth/register | Register new user |
| POST | /api/v1/auth/login | Login |
| POST | /api/v1/auth/refresh | Refresh access token |
| GET | /api/v1/users/me | Get current user |
| PATCH | /api/v1/users/me | Update current user |
| GET | /api/v1/users/ | List all users |

## Running Tests

```bash
pytest --cov=app tests/
```

## Generate a new migration

```bash
alembic revision --autogenerate -m "describe your change"
alembic upgrade head
```
