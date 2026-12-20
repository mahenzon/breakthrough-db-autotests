# Python Breakthrough database homework

Practice SQLite and PostgreSQL in the [Python Breakthrough course](https://web.mahenzon.ru/).
The checker uses Python 3.14.

## Start here

For homework, copy [tasks/](tasks/) with its tracked hidden files and follow
the [student setup](tasks/README.md). Leave out local environments and credentials.

To use the local checker, open the repository root, install
[uv](https://docs.astral.sh/uv/getting-started/installation/) and run

```sh
uv sync --locked
uv run python -m pytest --pyargs testing -m sqlite
```

`No homework started` is expected. Implement `create_tables` in
[hw_01_sqlite.py](tasks/solutions/hw_01_sqlite.py) and rerun the tests.
Starting one function enables the whole assignment. SQLite needs no server.

## Run or debug in your IDE

After `uv sync --locked`, choose **SQLite homework**, **PostgreSQL homework**,
**All homework** or **Checker tests**.

- **VS Code** — Install the recommended extensions. Use `Python: Select Interpreter`
  → `.venv`, then **Run and Debug** → your profile → **F5**.
- **PyCharm** — Select `.venv` in **Settings → Python Interpreter**.
  Pick a profile and click **Run** or **Debug**.

## Run from the terminal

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

The [checker workflow](.github/workflows/checker.yaml) runs on pull requests
and pushes to `master`. To run the checks locally, use

```sh
uv run ruff check
uv run ruff format --check
uv run python -m pytest tests
```

Set `RUN_POSTGRES_TESTS=1` to include the connection-isolation test on a
disposable PostgreSQL server. The remaining regression tests run without one.

The [student workflow](tasks/.github/workflows/homework-checks.yaml) calls
[check-homework.yaml](.github/workflows/check-homework.yaml) at `v1`.
To release, point `v1` at a tested commit and verify a fresh copy of the starter.
See [GitHub checks](tasks/README.md#github-checks) for settings and reports.
