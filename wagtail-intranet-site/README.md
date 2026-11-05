# wagtail-intranet-site

A prototype intranet built with [Wagtail](https://wagtail.org/) (Django). It has section and content pages with breadcrumbs, "on this page" navigation, publishing information and fictional example content.

## Requirements

- Python 3.13 (for example, installed with `pyenv install 3.13`)
- [Poetry](https://python-poetry.org/) 2.x
- Node.js 24 LTS and npm 11 (version pinned in `.node-version`; for example, with fnm, nodenv or mise, or `nvm install $(cat .node-version)`)

Run every command in this README from this directory (`wagtail-intranet-site/`).

## Setup

1. Create a virtual environment and install the dependencies from `poetry.lock`:

   ```bash
   poetry env use 3.13
   poetry install
   ```

2. Install the Node dependencies:

   ```bash
   nvm use $(cat .node-version)
   npm install
   ```

3. Create the database tables:

   ```bash
   poetry run python manage.py migrate
   ```

4. Create the example pages and a local admin user:

   ```bash
   poetry run python manage.py seed_pages --create-dev-user
   ```

   You can safely run this command more than once. It updates existing pages and does not create duplicates. Leave out `--create-dev-user` if you'd rather create your own user with `poetry run python manage.py createsuperuser`.

5. Start the development server:

   ```bash
   poetry run python manage.py runserver
   ```

The site is at <http://127.0.0.1:8000/> and the Wagtail admin is at <http://127.0.0.1:8000/admin/>.

### Local admin user

`--create-dev-user` creates a superuser with the username `admin` and the password `dev-password-123`. It is for local development only. The command refuses to create the user unless `DEBUG` is on.

### Resetting the database

The SQLite database (`db.sqlite3`) is git-ignored. To start again, delete it and repeat steps 3 and 4.

## Project layout

| Path | Purpose |
| --- | --- |
| `config/` | Project settings (`base`, `dev`, `production`), URLs and base templates |
| `home/` | The home page model and templates |
| `content/` | Section and content page models, StreamField blocks (`blocks.py`), templates and the `seed_pages` command |
| `content/seed_data.py` | The fictional example pages |
| `search/` | The search view and template |

Settings default to `config.settings.dev`. `config/settings/production.py` reads `SECRET_KEY` from the `DJANGO_SECRET_KEY` environment variable and `ALLOWED_HOSTS` from `DJANGO_ALLOWED_HOSTS` (comma-separated), and fails at startup if either is missing. It is still not ready for deployment: it has no production database, static file serving or security headers.

## Running the tests

```bash
poetry run pytest
```

The tests use pytest and pytest-django. `python manage.py test` will not find them. A test run also measures line and branch coverage, and fails if coverage drops below 100%. When you change behaviour, add or update tests in `content/tests/`, `home/tests.py` or `search/tests.py`.

## Linting, formatting and type checking

```bash
poetry run ruff check .          # lint (add --fix to auto-fix)
poetry run ruff format .         # format
poetry run ruff format --check . # check formatting only
poetry run mypy .                # type check (uses the django-stubs plugin)
```

All configuration is in `pyproject.toml`.

## Pre-commit hooks

The hooks run ruff (lint and format) and mypy on every commit. The configuration is in `.pre-commit-config.yaml` at the repository root. Install the hooks once:

```bash
poetry run pre-commit install
```

To run them against all files:

```bash
poetry run pre-commit run --all-files
```

## Before you push

```bash
poetry run ruff check . && poetry run ruff format --check . && poetry run mypy . && poetry run pytest
```