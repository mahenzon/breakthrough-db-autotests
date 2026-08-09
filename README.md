# Python autotests for db lessons

Landing:

http://web.mahenzon.ru/


## How To

### Write code

[Clone and prepare package](./tasks/README.md)

### Run tests


**Minimal run:**

```shell
uv run \
  --with "py-db-autotests@git+https://github.com/mahenzon/breakthrough-db-autotests.git@v1" \
  pytest --pyargs testing
```

#### Recipes

**With coverage:**


```shell
uv run \
  --with "py-db-autotests@git+https://github.com/mahenzon/breakthrough-db-autotests.git@v1" \
  pytest --pyargs testing \
    --cov=solutions \
    --cov-report=term-missing \
    --cov-report=html
```


**For SQLite only:**

```shell
uv run \
  --with "py-db-autotests@git+https://github.com/mahenzon/breakthrough-db-autotests.git@v1" \
  pytest --pyargs testing -m sqlite
```

**For SQLite + coverage:**

```shell
uv run \
  --with "py-db-autotests@git+https://github.com/mahenzon/breakthrough-db-autotests.git@v1" \
  pytest --pyargs testing -m sqlite \
    --cov=solutions \
    --cov-report=term-missing \
    --cov-report=html
```

**For Postgres + coverage:**

Run Postgres with db name, username, password being `postgres`.
Or set your values for tests using env vars,
for example `export TEST_CONFIG__PG__PASSWORD=password`.


> [!TIP]
> Note that marker is `psycopg` - we check your experience with this lib.
>
> And running with `-vv` will show you more detailed errors.


```shell
uv run \
  --with "py-db-autotests@git+https://github.com/mahenzon/breakthrough-db-autotests.git@v1" \
  pytest --pyargs testing -vv -m psycopg \
    --cov=solutions \
    --cov-report=term-missing \
    --cov-report=html
```

### Run checks on GitHub

The `tasks` starter folder already includes
`.github/workflows/homework-checks.yaml`. Keep this hidden directory alongside
`pyproject.toml` and the `solutions` package when copying `tasks`, then commit
and push the project.

GitHub runs the checks on pushes to `master`, `main`, or `dev` and whenever a
pull request is opened or updated. The run shows pytest output and a coverage
summary. When coverage exists, it also contains a `homework-coverage` HTML
artifact for seven days. The workflow uses the latest validated checks in the
compatible `v1` channel and does not require secrets.

#### Optional CI settings

The defaults are Python `3.14`, uv `0.12.2`, and seven-day artifact retention.
To change any of them, add only the desired values to the bundled workflow:

```yaml
jobs:
  check:
    uses: mahenzon/breakthrough-db-autotests/.github/workflows/check-homework.yaml@v1
    with:
      python-version: "3.14"
      uv-version: "0.12.2"
      artifact-retention-days: 14
```

The central reusable workflow lives in
`.github/workflows/check-homework.yaml` because GitHub requires reusable
workflows there. It only accepts `workflow_call`, so it does not run in this
repository unless another workflow calls it.
