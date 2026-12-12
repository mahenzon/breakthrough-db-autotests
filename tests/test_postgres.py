import os

import pytest

from testing.settings import settings
from testing.test_hw_02_psycopg.conftest import assert_recipes_table_exists
from testing.test_hw_02_psycopg.conftest import connect
from testing.test_hw_02_psycopg.db import create_recipe_tables
from testing.test_hw_02_psycopg.db import validate_database_for_tests_name


@pytest.mark.parametrize("name", ["postgres", "test-invalid", "test_db.other"])
def test_reject_unsafe_database_names(name: str) -> None:
    with pytest.raises(ValueError, match="testing db"):
        validate_database_for_tests_name(name)


@pytest.mark.skipif(
    os.getenv("RUN_POSTGRES_TESTS") != "1",
    reason="Requires a disposable PostgreSQL server",
)
def test_recipe_tables_are_local_to_each_connection() -> None:
    db = settings.pg.admin_db
    with connect(db) as first, connect(db) as second:
        create_recipe_tables(first)
        first.execute(
            "insert into recipes (title, category, cooking_time) "
            "values ('Soup', 'Lunch', 10)"
        )
        first.commit()

        create_recipe_tables(second)
        assert second.execute("select count(*) from recipes").fetchone() == (0,)
        assert first.execute("select title from recipes").fetchone() == ("Soup",)
        assert_recipes_table_exists(first)
