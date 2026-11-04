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

3. Create a superuser so you can log in to the Wagtail admin:

   ```bash
   poetry run python manage.py createsuperuser
   ```

4. Start the development server:

   ```bash
   poetry run python manage.py runserver
   ```

The site is then available at <http://127.0.0.1:8000/> and the Wagtail admin at <http://127.0.0.1:8000/admin/>.
