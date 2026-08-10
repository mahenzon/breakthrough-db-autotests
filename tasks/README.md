The `tasks` folder is your homeworks project folder.

Download `tasks` and rename to something like `db_homeworks_solutions`. Open this folder as your project.

The `solutions` package should not be renamed, tests search for `solutions` package.

Edit code in homeworks files.

Run `uv sync` once to install the `solutions` package to make it discoverable by pytest.

## Run tests locally

From the project root:

```shell
uv run \
  --with "py-db-autotests@git+https://github.com/mahenzon/breakthrough-db-autotests.git@v1" \
  pytest --pyargs -s -vv testing
```

PostgreSQL tests expect a local server on port `5432` with user `postgres` and password `password`.

## Run checks on GitHub

This starter already includes `.github/workflows/homework-checks.yaml`. Keep the
hidden `.github` directory when copying the project and commit it with the rest
of your work. Delete the workflow if you do not want GitHub checks.

GitHub will run the latest validated `v1` checks with PostgreSQL automatically
on pushes to `master` or `main` and whenever a pull request is opened or
updated. No secrets or other configuration are required. Open the Actions run
to see test results, the coverage summary, and the downloadable HTML coverage
report.

The defaults are Python `3.14`, uv `0.12.2`, and seven-day artifact retention.
To override them, add the desired values under the workflow's `check` job:

```yaml
jobs:
  check:
    uses: mahenzon/breakthrough-db-autotests/.github/workflows/check-homework.yaml@v1
    with:
      python-version: "3.14"
      uv-version: "0.12.2"
      artifact-retention-days: 14
```
