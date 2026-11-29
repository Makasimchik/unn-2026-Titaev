.RECIPEPREFIX := >
PYTHON ?= python

.PHONY: test format-check format lint lint-fix typecheck check

test:
>$(PYTHON) -m unittest discover -s bot/tests -v

format-check:
>$(PYTHON) -m ruff format --check bot

format:
>$(PYTHON) -m ruff format bot

lint:
>$(PYTHON) -m ruff check bot

lint-fix:
>$(PYTHON) -m ruff check --fix bot

typecheck:
>$(PYTHON) -m mypy bot

check: format-check lint typecheck test