.PHONY: install run test verify quality

install:
	python -m pip install -e ".[dev]"

run:
	python -m road_risk.interfaces.cli --root .

test:
	pytest

verify:
	python scripts/verify_project.py

quality:
	ruff check src tests scripts
	mypy src
	bandit -r src
