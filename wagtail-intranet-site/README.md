# wagtail-intranet-site

## Setup

This project uses [Poetry](https://python-poetry.org/) and requires Python 3.13 (for example, installed with `pyenv install 3.13`). From the project root, run `poetry env use 3.13` to create a virtual environment with the right Python version, then `poetry install` to install Django and Wagtail from `poetry.lock`. Run commands inside the environment with `poetry run <command>`, for example `poetry run python manage.py runserver`.
