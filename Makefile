.PHONY: install test lint typecheck check run

install:
	python -m pip install -e ".[dev]"

test:
	pytest

lint:
	ruff check .

typecheck:
	mypy src

run:
	uvicorn apex_api.main:app --reload

check: lint typecheck test

