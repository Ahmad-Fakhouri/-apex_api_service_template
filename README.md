# Apex API Service Template

Apex API is a FastAPI customer service with separate domain, repository, service, schema, configuration, and HTTP layers.

## Features

- FastAPI app with customer create/read endpoints.
- Domain, repository, service, schema, and API layers kept separate.
- Config loaded from environment variables.
- Health endpoint suitable for container orchestration.
- TestClient API tests and pure service tests.
- Dockerfile, `.env.example`, Makefile, and GitHub Actions CI.

## Technology Choices

- **FastAPI** provides typed routing, dependency injection, validation integration, and OpenAPI docs.
- **Pydantic** validates request and response data at the HTTP boundary.
- **Repository pattern** keeps storage details outside business logic.
- **Service layer** contains use cases that can be tested without an HTTP server.
- **Docker** packages the API consistently for local or hosted execution.
- **pytest and TestClient** cover both service behavior and HTTP contracts.

## Quick Start

```bash
python -m pip install -e ".[dev]"
uvicorn apex_api.main:app --reload
pytest
```

Open:

- `http://localhost:8000/docs`
- `http://localhost:8000/health`

## Docker

```bash
docker build -t apex-api .
docker run --rm -p 8000:8000 apex-api
```

## Architecture

- `schemas.py` owns HTTP data contracts.
- `domain.py` defines customers and business exceptions.
- `repository.py` owns persistence behavior.
- `service.py` implements customer use cases.
- `main.py` wires dependencies and translates domain errors into HTTP responses.

The current repository is in memory. It can be replaced with SQLAlchemy and PostgreSQL while preserving the service interface.
