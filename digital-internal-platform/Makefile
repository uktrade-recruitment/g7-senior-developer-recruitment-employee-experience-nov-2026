POETRY_RUN := poetry run
MANAGE := $(POETRY_RUN) python manage.py
# Extra arguments for `playwright install`, for example --with-deps in CI.
PLAYWRIGHT_ARGS ?=

.DEFAULT_GOAL := help

.PHONY: help env install node setup migrate seed run superuser \
	test e2e browsers lint lint-fix format format-check typecheck check \
	hooks pre-commit

help: ## Show this list of commands
	@grep -E '^[a-zA-Z0-9_-]+:.*?## ' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?## "} {printf "  %-14s %s\n", $$1, $$2}'

env: ## Create the Poetry virtual environment (Python 3.13)
	poetry env use 3.13

install: ## Install the Python dependencies
	poetry install

node: ## Install the Node dependencies
	npm install

setup: env install node migrate seed ## Full first-time local setup

migrate: ## Create or update the database tables
	$(MANAGE) migrate

seed: ## Create the example pages and a local admin user
	$(MANAGE) seed_pages --create-dev-user

superuser: ## Create your own admin user
	$(MANAGE) createsuperuser

run: ## Start the development server
	$(MANAGE) runserver

test: ## Run the unit tests (100% coverage required)
	$(POETRY_RUN) pytest

browsers: ## Install the Playwright browser
	$(POETRY_RUN) playwright install $(PLAYWRIGHT_ARGS) chromium

e2e: ## Run the Playwright browser tests (add ARGS=--headed to watch)
	$(POETRY_RUN) pytest e2e -o addopts="" $(ARGS)

lint: ## Lint with ruff
	$(POETRY_RUN) ruff check .

lint-fix: ## Lint with ruff and auto-fix
	$(POETRY_RUN) ruff check --fix .

format: ## Format with ruff
	$(POETRY_RUN) ruff format .

format-check: ## Check formatting only
	$(POETRY_RUN) ruff format --check .

typecheck: ## Type check with mypy
	$(POETRY_RUN) mypy .

check: lint format-check typecheck test ## Run every check before you push

hooks: ## Install the pre-commit hooks
	$(POETRY_RUN) pre-commit install --config digital-internal-platform/.pre-commit-config.yaml

pre-commit: ## Run the pre-commit hooks against all files
	$(POETRY_RUN) pre-commit run --config .pre-commit-config.yaml --all-files
