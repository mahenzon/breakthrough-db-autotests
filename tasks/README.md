The `tasks` folder is your homeworks project folder.

Download `tasks` and rename to something like `db_homeworks_solutions`. Open this folder as your project.

The `solutions` package should not be renamed, tests search for `solutions` package.

Edit code in homeworks files.

Run `uv sync` once to install the `solutions` package to make it discoverable by pytest.

## Run checks on GitHub

1. Copy the
   [homework workflow](https://github.com/mahenzon/breakthrough-db-autotests/blob/v1/templates/homework-checks.yaml)
   to `.github/workflows/homework-checks.yaml` in your homework repository.
2. Commit the workflow and push to `master`, `main`, or `dev`.

GitHub will run the latest validated `v1` checks with PostgreSQL automatically.
No secrets or other configuration are required. Open the Actions run to see test
results, the coverage summary, and the downloadable HTML coverage report.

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
