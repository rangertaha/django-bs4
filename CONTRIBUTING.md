# Contributing

Bug reports and pull requests are welcome.

## Development

You need [uv](https://docs.astral.sh/uv/). Clone the repo and install the
dev dependencies:

```sh
uv sync --group dev
```

The demo project in `demo/` uses the code in `src/` directly:

```sh
uv run python demo/manage.py runserver
```

Run the same checks CI runs before opening a pull request:

```sh
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
uv run pip-audit --skip-editable
uv run --extra docs sphinx-build -W -b html docs docs/_build/html
```

## Pull requests

Keep a pull request to one change, add a test for any bug it fixes, and add a
line under `## [Unreleased]` in `CHANGELOG.md` for anything a user would notice.
