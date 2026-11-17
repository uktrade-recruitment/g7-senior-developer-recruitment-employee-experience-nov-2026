This repository contains the technical test for the November 2026 G7 senior developer recruitment campaign for the Employee Experience portfolio. The code is in `digital-internal-platform/`, a Wagtail (Django) Digital Internal Platform that uses Poetry and Python 3.13. Run all commands from that directory with `make` (see the `Makefile`; `make help` lists every command). `digital-internal-platform/README.md` is the main guide for setting up and working on the project.

The `home` and `search` apps and the split `config/settings` (base, dev, production) come from `wagtail start`. Settings default to `config.settings.dev`. `production.py` is not ready for deployment. The `content` app holds the custom work: section and content page models, StreamField blocks in `blocks.py`, templates with breadcrumbs, "on this page" navigation and publishing information, and fictional example pages defined in `content/seed_data.py`.

To set up locally, run `make env`, then `make install`, then `make migrate`, then `make seed` (or `make setup` to do all of these plus the Node install). The `seed_pages` command is safe to run more than once. `--create-dev-user` creates a local-only `admin` user, and the command refuses to do so unless `DEBUG` is on. Start the site with `make run`. The SQLite database `db.sqlite3` is git-ignored, so recreate it locally rather than committing it. Do not commit generated files such as `.coverage` or test output.

Run the tests with `make test`. The tests are pytest-django functions, so `python manage.py test` will not find them. The Playwright browser tests in `e2e/` run separately with `make e2e` (install the browser once with `make browsers`). The test run fails if line and branch coverage drops below 100%, so every behaviour change needs tests. Add or update them in `content/tests/`, `home/tests.py` or `search/tests.py`.

Code must pass `make lint`, `make format-check` and `make typecheck`. All three are configured in `pyproject.toml`, and the pre-commit hooks in `digital-internal-platform/.pre-commit-config.yaml` run them on every commit. Before finishing a change, run `make check`.

Write views as Django class-based views only (see `SearchView` in `search/views.py`), not function views.

Keep changes small and consistent with the existing structure. Keep `digital-internal-platform/README.md` up to date when setup steps or tooling change.
