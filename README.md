# Task Manager API

A simple Task Manager REST API built with FastAPI and PostgreSQL.

## Stack

- **FastAPI** — web framework
- **SQLAlchemy** — ORM
- **PostgreSQL** — database
- **Pydantic v2** — validation

## Setup

```bash
# Install dependencies
poetry install

# Create .env file
APP_NAME=Task Manager
VERSION=1.0.0
API_VERSION=/api/v1
DATABASE_URL=postgresql://user:password@localhost:5432/taskdb

# Run server
poetry run uvicorn app.main:app --reload
```

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/v1/tasks` | Get all tasks |
| `GET` | `/api/v1/tasks/{id}` | Get task by ID |
| `POST` | `/api/v1/tasks` | Create a task |
| `PATCH` | `/api/v1/tasks/{id}` | Update a task |
| `DELETE` | `/api/v1/tasks/{id}` | Delete a task |

## Response Format

Every response follows this shape:

```json
{
  "status": true,
  "status_code": 200,
  "message": "Task fetched successfully",
  "data": {}
}
```

## Docs

- Swagger UI → http://localhost:8000/docs