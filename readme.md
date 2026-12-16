# Local Backend Lab

A backend API built with **FastAPI** and **PostgreSQL**, containerized with **Docker Compose**. It supports user registration and login with bcrypt-hashed passwords and session tokens, plus an authenticated item catalog.

Built as a hands-on project to practice how a real backend fits together end to end: HTTP endpoints, input validation, SQL, authentication, automated tests, and containerized deployment — all running locally with one command.

## Tech stack

- **Python / FastAPI** — API endpoints, served by uvicorn
- **Pydantic** — request validation (for example, item name minimum length, price must be greater than 0, email format)
- **PostgreSQL** — users, items, and session tables, accessed with psycopg using parameterized queries
- **bcrypt** — password hashing; plain-text passwords are never stored
- **pytest + FastAPI TestClient** — endpoint tests
- **Docker / Docker Compose** — API and database run as separate services

## How it works

```
Browser / client
      │  HTTP (port 8000)
      ▼
┌─────────────┐   SQL (Compose network, host "db")   ┌──────────────┐
│  api        │ ───────────────────────────────────▶ │  db          │
│  FastAPI +  │                                      │  PostgreSQL  │
│  uvicorn    │                                      │  named volume│
└─────────────┘                                      └──────────────┘
```

- The API reaches the database using the Compose service name `db` as the hostname. Inside the API container, `localhost` would mean the API container itself, not the database.
- Database data lives in a named Docker volume, so it survives container restarts (`docker compose down` keeps it; `docker compose down -v` deletes it).
- On first startup, `database/schema.sql` is mounted into PostgreSQL's init directory so the tables are created automatically.
- Configuration (database name, user, password) comes from environment variables, not hard-coded values. See `.env.example`.

## Endpoints

| Method | Path          | Auth        | Description                                   |
|--------|---------------|-------------|-----------------------------------------------|
| GET    | `/health`     | —           | Health check                                  |
| GET    | `/db-check`   | —           | Checks the database connection                |
| POST   | `/register`   | —           | Register a user (password stored bcrypt-hashed) |
| POST   | `/login`      | —           | Log in; returns a session token               |
| GET    | `/items`      | —           | List items (optional `?limit=`)               |
| GET    | `/items/{id}` | —           | Get one item by id                            |
| POST   | `/items`      | `X-Token` header | Create an item; token must match a session |

Interactive API docs are available at `http://localhost:8000/docs` when the app is running.

## Run it locally

Prerequisites: Docker with Docker Compose.

```bash
# 1. Create your environment file from the example, then edit the values
cp .env.example .env

# 2. Build and start the API and database
docker compose up --build
```

Then open `http://localhost:8000/docs`, or try it from a terminal:

```bash
# Register
curl -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{"name": "Test User", "email": "test@example.com", "password": "pass123"}'

# Log in (returns a session token)
curl -X POST http://localhost:8000/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "pass123"}'

# Create an item using the token from login
curl -X POST http://localhost:8000/items \
  -H "Content-Type: application/json" \
  -H "X-Token: PASTE_TOKEN_HERE" \
  -d '{"name": "Keyboard", "price": 80}'
```

Stop everything with `docker compose down`. Add `-v` only if you also want to delete the database volume and start fresh.

## Tests

Endpoint tests live in `api/tests/test_api.py` and cover the health check, registration, login, failed login (401), creating an item without a token (422), and creating an item with a valid token.

The tests talk to a real PostgreSQL database, so the database must be reachable and the `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, and `DB_PASSWORD` environment variables must be set (for a database started with Docker Compose, `DB_HOST` is `localhost` when running tests from your machine).

```bash
cd api
python -m pytest
```

## Project structure

```
local-backend-lab/
├── api/
│   ├── main.py            # FastAPI app: endpoints, validation, auth, SQL
│   ├── Dockerfile         # API image (requirements installed before code copy, for layer caching)
│   ├── requirements.txt
│   └── tests/
│       └── test_api.py    # pytest endpoint tests
├── database/
│   └── schema.sql         # users, items, session tables
├── docker-compose.yml     # api + db services, named volume, environment
├── .env.example           # example configuration (copy to .env)
├── python-practice/       # early Python practice exercises
└── side-quests/           # small experiments (pytest, Docker Compose)
```

## What I practiced building this

- Designing REST endpoints with validation that rejects bad input before it reaches the database
- Parameterized SQL queries (`%s` placeholders) instead of string-built SQL, to prevent SQL injection
- Password storage with bcrypt and session-token authentication checked against a database table
- Writing endpoint tests first for the happy path, then for failure cases (wrong credentials, missing token)
- Containerizing an app and its database: Dockerfile layer caching, Compose networking and service-name DNS, environment-based configuration, and persistent volumes

## Next steps

- Token expiry and logout
- Proper 404 responses for missing items
- CI pipeline to run tests on every push
