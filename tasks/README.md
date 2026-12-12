# Database homework

Open this folder as your project. You can rename the folder. Keep the
`solutions` package, module names and function signatures unchanged.
When copying the starter, include `.python-version`, `.vscode`, `.run`,
`.gitignore` and `.github`.

## First run

Install [Git](https://git-scm.com/downloads) and
[uv](https://docs.astral.sh/uv/getting-started/installation/). In the
directory containing this README, run

```sh
uv sync
uv run python -m pytest -m sqlite
```

uv prepares Python 3.14 in `.venv` and installs the checker from GitHub.
An untouched starter reports `No homework started` and exits successfully.
Start with `create_tables` in [hw_01_sqlite.py](solutions/hw_01_sqlite.py).
As soon as you implement a function, all tests for that assignment run.
Some will fail until you finish the remaining functions.

## Run or debug in your IDE

Choose **SQLite homework**, **PostgreSQL homework**, or **All homework**.

- **VS Code** — Install the recommended Python and Python Debugger extensions.
  Use `Python: Select Interpreter` to select this project's `.venv`, then
  choose the profile in **Run and Debug** and press **F5**.
- **PyCharm** — In **Settings → Python Interpreter**, select the existing
  `.venv` environment. Pick a shared profile from the run menu and click
  **Run** or **Debug**.

## Terminal commands

```sh
uv run python -m pytest -vv
uv run python -m pytest -vv -m sqlite
uv run python -m pytest -vv -m psycopg
uv run python -m pytest --cov=solutions --cov-branch --cov-report=term-missing --cov-report=html
```

The coverage report is in `htmlcov/index.html`. Untouched and missing
assignments are skipped. To update the local checker within the `v1` release
channel, run `uv sync --upgrade-package py-db-autotests`.

## PostgreSQL

[hw_02_psycopg.py](solutions/hw_02_psycopg.py) needs a disposable local
PostgreSQL server. If you have Docker, run this in another terminal and
stop it with **Ctrl+C** when you finish.

```sh
docker run --rm -p 127.0.0.1:5432:5432 -e POSTGRES_PASSWORD=password postgres:18-alpine
```

The checker connects to `localhost:5432` as `postgres` with the local demo
password `password`. It connects to the `postgres` database and creates
`test_sql_course` if needed. The role needs permission to create that database
or access to an existing one, plus permission to create temporary tables.
Use the supplied connection and refer to the table as `recipes`.

To change these defaults, set environment variables in your shell or local
IDE run settings. Keep credentials out of shared configuration files.

| Environment variable | Default |
| --- | --- |
| `TEST_CONFIG__PG__HOST` | `localhost` |
| `TEST_CONFIG__PG__PORT` | `5432` |
| `TEST_CONFIG__PG__USER` | `postgres` |
| `TEST_CONFIG__PG__PASSWORD` | `password` |
| `TEST_CONFIG__PG__ADMIN_DB` | `postgres` |
| `TEST_CONFIG__PG__TESTING_DB` | `test_sql_course` (must start with `test_`) |

## GitHub checks

Commit the included [workflow](.github/workflows/homework-checks.yaml) in the
root of your homework repository. GitHub Actions runs the `v1` checker with
PostgreSQL on pushes to `master`, `main` or `dev` and on pull requests.
No repository secrets are required. Remove the workflow to opt out.

Open the Actions run for pytest output and the coverage summary. When
coverage is available, download the `homework-coverage` HTML artifact within
seven days. To override the defaults, add `with` under the `check` job.

```yaml
jobs:
  check:
    uses: mahenzon/breakthrough-db-autotests/.github/workflows/check-homework.yaml@v1
    with:
      python-version: "3.14"
      uv-version: "0.12.2"
      artifact-retention-days: 14
```
