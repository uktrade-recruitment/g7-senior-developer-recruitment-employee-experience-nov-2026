# wagtail-intranet-site

## Setup

This project uses [Poetry](https://python-poetry.org/) and requires Python 3.13 (for example, installed with `pyenv install 3.13`).

1. From the project root, create a virtual environment with the right Python version and install the dependencies from `poetry.lock`:

   ```bash
   poetry env use 3.13
   poetry install
   ```

2. Create the database tables:

   ```bash
   poetry run python manage.py migrate
   ```

3. Create the example pages, plus a local admin user:

   ```bash
   poetry run python manage.py seed_pages --create-dev-user
   ```

   You can then log in at <http://127.0.0.1:8000/admin/> with the username `admin` and the password `dev-password-123`. Leave out `--create-dev-user` if you would rather create your own with `poetry run python manage.py createsuperuser`.

4. Start the development server:

   ```bash
   poetry run python manage.py runserver
   ```

The site is then available at <http://127.0.0.1:8000/> and the Wagtail admin at <http://127.0.0.1:8000/admin/>.

## Linting and formatting

```bash
poetry run ruff check .          # lint (add --fix to auto-fix)
poetry run ruff format .         # format
poetry run ruff format --check . # check formatting only
```

## Type checking

mypy runs with the django-stubs plugin (configured in `pyproject.toml`):

```bash
poetry run mypy .
```

## Pre-commit hooks

Ruff lint and format checks and mypy run on every commit. Install the hook once (from this directory):

```bash
poetry run pre-commit install
```

Run the hooks against all files manually with `poetry run pre-commit run --all-files`.

## Running the tests

```bash
poetry run pytest
```

## Example content

The example pages are fictional. They are defined in `content/seed_data.py` and created by the `seed_pages` command, which is safe to run more than once. The `admin` user is for local development only. The command refuses to create it unless `DEBUG` is on.
