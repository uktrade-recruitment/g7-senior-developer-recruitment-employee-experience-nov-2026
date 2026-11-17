# digital-internal-platform

A Digital Internal Platform built with [Wagtail](https://wagtail.org/) (Django). It has section and content pages with breadcrumbs, "on this page" navigation, publishing information and fictional example content.

## Requirements

- Python 3.13 (version pinned in `.python-version`; for example, installed with `pyenv install 3.13`)
- [Poetry](https://python-poetry.org/) 2.x
- Node.js 24 LTS and npm 11 (version pinned in `.node-version`; for example, with fnm, nodenv or mise, or `nvm install $(cat .node-version)`)

Run every command in this README from this directory (`digital-internal-platform/`). Commands are wrapped in a `Makefile`; run `make help` to list them all.

## Setup

For a one-step setup, run `make setup`. It runs steps 1 to 4 below. The individual steps are:

1. Create a virtual environment and install the dependencies from `poetry.lock`:

   ```bash
   make env
   make install
   ```

2. Install the Node dependencies:

   ```bash
   nvm use $(cat .node-version)
   make node
   ```

3. Create the database tables:

   ```bash
   make migrate
   ```

4. Create the example pages and a local admin user:

   ```bash
   make seed
   ```

   You can safely run this command more than once. It updates existing pages and does not create duplicates. `make seed` passes `--create-dev-user`; if you'd rather create your own user, run `poetry run python manage.py seed_pages` and then `make superuser`.

5. Start the development server:

   ```bash
   make run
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
| `search/` | The search view, its form (`forms.py`) and template |
| `config/templates/dip/` | The plain, unstyled `django-crispy-forms` template pack used to render forms |

### Forms

Forms are Django forms rendered with [django-crispy-forms](https://pypi.org/project/django-crispy-forms/). Set the form's layout and method on a `FormHelper` in the form class, then render it with `{% crispy form %}` (see `search/forms.py` and `search/templates/search/search.html`). The project uses its own `dip` template pack, which outputs plain HTML so that the site's own CSS applies. Do not write form HTML by hand.

### Views

Write views as Django class-based views (see `SearchView` in `search/views.py`), not function views. Register them in the URLconf with `.as_view()`.

Settings default to `config.settings.dev`. `config/settings/production.py` reads `SECRET_KEY` from the `DJANGO_SECRET_KEY` environment variable and `ALLOWED_HOSTS` from `DJANGO_ALLOWED_HOSTS` (comma-separated), and fails at startup if either is missing. It is still not ready for deployment: it has no production database, static file serving or security headers.

## Running the tests

```bash
make test
```

The tests use pytest and pytest-django. `python manage.py test` will not find them. A test run also measures line and branch coverage, and fails if coverage drops below 100%. When you change behaviour, add or update tests in `content/tests/`, `home/tests.py` or `search/tests.py`.

## Running the browser tests

The Playwright tests in `e2e/` cover the main user journeys: navigating from the home page, breadcrumbs, "on this page" links, internal links, publishing information, search and 404s. They start a live server with a seeded temporary database. `make test` ignores them. Install the browser once, then run:

```bash
make browsers
make e2e
```

Add `ARGS=--headed` (`make e2e ARGS=--headed`) to watch the browser.

## Linting, formatting and type checking

```bash
make lint          # lint (make lint-fix to auto-fix)
make format        # format
make format-check  # check formatting only
make typecheck     # type check (uses the django-stubs plugin)
```

All configuration is in `pyproject.toml`.

## Pre-commit hooks

The hooks run ruff (lint and format) and mypy on every commit. The configuration is in `.pre-commit-config.yaml` in this directory. Install the hooks once:

```bash
make hooks
```

To run them against all files:

```bash
make pre-commit
```

## Before you push

```bash
make check
```

This runs `make lint`, `make format-check`, `make typecheck` and `make test`.

## Continuous integration

The GitHub Actions workflow in `.github/workflows/ci.yml` (at the repository root) runs on every pull request and every push to `main`. It has two jobs that run in parallel:

| Job | What it runs |
| --- | --- |
| `checks` | `make lint`, `make format-check`, `make typecheck` and `make test` (including the 100% coverage requirement) |
| `e2e` | `make e2e`: the Playwright browser tests in `e2e/`, using headless Chromium |

Pre-commit runs only the fast checks (ruff and mypy). The unit tests and browser tests run in CI, so run `make check` and `make e2e` before you push. A new push to the same branch cancels any CI run still in progress. If the `e2e` job fails, the `test-results` folder is uploaded as an artifact, if one was created.