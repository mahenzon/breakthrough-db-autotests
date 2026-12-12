# Python Breakthrough database homework

Practice SQL with Python 3.14 and check your solutions locally or on GitHub.
The [course](https://web.mahenzon.ru/) covers SQLite and PostgreSQL with
psycopg. Each starter file contains the assignment and function signatures.

## Start here

For your own homework repository, **copy the [tasks](tasks/) folder**
and open the copy as your project. Include the tracked hidden files and
leave out any local virtual environments or credentials.
Follow the [standalone setup](tasks/README.md). It installs the released
`v1` checker.

To try the exercises or work on the checker in this checkout, open the repository
root. Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and run

```sh
uv sync --locked
uv run python -m pytest --pyargs testing -m sqlite
```

This uses the local checker and creates a Python 3.14 environment in `.venv`.
SQLite needs no server. Start by implementing `create_tables` in
[hw_01_sqlite.py](tasks/solutions/hw_01_sqlite.py), then rerun the command.
An untouched starter reports `No homework started` and exits successfully.
Implementing one function enables the entire assignment, so failures in
unfinished functions are expected.

## Run or debug in your IDE

After syncing, use the interpreter from the `.venv` in the folder you opened.
The shared profiles are **All homework**, **SQLite homework**, and
**PostgreSQL homework**. The full checkout also has **Checker tests** for
the checker's own regression suite.

- **VS Code** — Install the recommended Python and Python Debugger extensions.
  Run `Python: Select Interpreter`, choose `.venv`, then pick a profile in
  **Run and Debug** and press **F5**.
- **PyCharm** — Under **Settings → Python Interpreter**, select the existing
  `.venv` environment. Choose a shared profile in the run menu and click
  **Run** or **Debug**.

## Run from the terminal

Run these commands from the same directory where you ran `uv sync`.

```sh
uv run python -m pytest --pyargs testing -vv
uv run python -m pytest --pyargs testing -vv -m sqlite
uv run python -m pytest --pyargs testing -vv -m psycopg
```

For [hw_02_psycopg.py](tasks/solutions/hw_02_psycopg.py), first follow the
[PostgreSQL setup](tasks/README.md#postgresql). Use a disposable local server.

To see missing lines and generate an HTML report, run

```sh
uv run python -m pytest --pyargs testing --cov=solutions --cov-branch --cov-report=term-missing --cov-report=html
```

Open `htmlcov/index.html`. Coverage counts started assignments only. Add
`-m sqlite` or `-m psycopg` to measure a single assignment.

## Working on the checker

The [checker workflow](.github/workflows/checker.yaml) runs lint, formatting,
regression tests and a starter smoke test on pull requests and pushes to
`master`. Run the same local checks after `uv sync --locked`.

```sh
uv run ruff check
uv run ruff format --check
uv run python -m pytest tests
```

Set `RUN_POSTGRES_TESTS=1` to include the connection-isolation test on a
disposable PostgreSQL server. The remaining regression tests run without one.

The [student workflow](tasks/.github/workflows/homework-checks.yaml) calls
[check-homework.yaml](.github/workflows/check-homework.yaml) at `v1`. See
[GitHub checks](tasks/README.md#github-checks) for triggers, reports and
version overrides. A push to `master` alone does not update the checker
students receive. Release a tested commit on the `v1` channel and verify it
from a fresh copy of the starter.
