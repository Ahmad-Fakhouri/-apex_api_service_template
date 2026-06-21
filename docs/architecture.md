# Architecture

Apex API uses a simple service-oriented structure:

- `schemas.py`: HTTP request and response models.
- `domain.py`: core business objects and exceptions.
- `repository.py`: persistence boundary.
- `service.py`: application behavior.
- `main.py`: FastAPI routes and dependency wiring.

The route layer translates domain exceptions into HTTP responses. The service layer can be tested without FastAPI, which keeps business behavior fast and reliable to test.

## Extension Ideas

- Replace the in-memory repository with SQLAlchemy.
- Add JWT auth and role-based permissions.
- Add Alembic migrations.
- Add request logging, metrics, and tracing.
- Add pagination and idempotency keys.

