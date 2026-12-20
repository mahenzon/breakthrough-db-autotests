# Database homework

Copy this folder, including `.python-version`, `.vscode`, `.run`, `.gitignore`
and `.github`. Open the copy as your project. Keep the `solutions` package,
module names and function signatures unchanged.

## First run

Install [Git](https://git-scm.com/downloads) and
[uv](https://docs.astral.sh/uv/getting-started/installation/).
From this folder, run the following to set up Python 3.14 and check SQLite.

```sh
uv sync
uv run python -m pytest -m sqlite
```

`No homework started` is expected. Implement `create_tables` in
[hw_01_sqlite.py](solutions/hw_01_sqlite.py) and rerun the tests.
Starting one function enables the whole assignment.

## Run or debug in your IDE

After `uv sync`, choose **SQLite homework**, **PostgreSQL homework** or **All homework**.

- **VS Code** — Install the recommended extensions. Use `Python: Select Interpreter`
  → `.venv`, then **Run and Debug** → your profile → **F5**.
- **PyCharm** — Select `.venv` in **Settings → Python Interpreter**.
  Pick a profile and click **Run** or **Debug**.

## Terminal commands

```sh
uv run python -m pytest -vv
uv run python -m pytest -vv -m sqlite
uv run python -m pytest -vv -m psycopg
uv run python -m pytest --cov=solutions --cov-branch --cov-report=term-missing --cov-report=html
```

Open `htmlcov/index.html` for coverage of started assignments.
Update the `v1` checker with `uv sync --upgrade-package py-db-autotests`.

## PostgreSQL

[hw_02_psycopg.py](solutions/hw_02_psycopg.py) needs a disposable local
PostgreSQL server. If you have Docker, run this in another terminal and
stop it with **Ctrl+C** when you finish.

```sh
docker run --rm -p 127.0.0.1:5432:5432 -e POSTGRES_PASSWORD=password postgres:19-alpine
```

The checker creates `test_sql_course` if needed. The role must be able to
create or access that database and create temporary tables. Use the supplied
connection and refer to the table as `recipes`.

Override defaults in your shell or local IDE settings. Keep credentials private.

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

Open the Actions run for pytest output and coverage. The `homework-coverage`
HTML report is available for seven days when generated.

CI uses Python 3.14 and uv 0.14.0 by default.
