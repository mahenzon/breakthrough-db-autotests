import re

import psycopg
from psycopg import sql as pg_sql


def validate_database_for_tests_name(database_name: str) -> None:
    if not database_name.startswith("test_"):
        msg = f"testing db must start with 'test_'. Got: {database_name!r}."
        raise ValueError(msg)

    if not re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_]*", database_name):
        msg = (
            f"testing db must be a simple PostgreSQL identifier. Got: {database_name!r}."
        )
        raise ValueError(
            msg,
        )


def database_exists(
    admin_conn: psycopg.Connection,
    database_name: str,
) -> bool:
    row = admin_conn.execute(
        """
        select 1
        from pg_database
        where datname = %s
        """,
        (database_name,),
    ).fetchone()

    return row is not None


def create_database(
    admin_conn: psycopg.Connection,
    database_name: str,
) -> None:
    validate_database_for_tests_name(database_name)

    admin_conn.execute(
        pg_sql.SQL("create database {}").format(
            pg_sql.Identifier(database_name),
        ),
    )


def ensure_database_exists(
    admin_conn: psycopg.Connection,
    database_name: str,
) -> None:
    validate_database_for_tests_name(database_name)

    if not database_exists(admin_conn, database_name):
        create_database(admin_conn, database_name)


def create_recipe_tables(conn: psycopg.Connection) -> None:
    # Each test owns a connection. Keep its table across commits until disconnect.
    conn.execute("set search_path to pg_temp")
    conn.execute("""
        create temporary table recipes (
            id serial primary key,
            title text not null,
            category text not null,
            cooking_time integer not null check (cooking_time > 0),
            extra_meta jsonb not null default '{}'::jsonb,
            created_at timestamp not null default now()
        )
        """)
