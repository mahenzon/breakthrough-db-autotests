from pathlib import Path

import pytest

from testing.homework_blocks import HomeworkBlock
from testing.homework_blocks import discover_homework_blocks

BLOCKS = pytest.StashKey[tuple[HomeworkBlock, ...]]()
IGNORED_BLOCKS = pytest.StashKey[set[str]]()


def pytest_configure(config: pytest.Config) -> None:
    """Register checker markers and discover blocks in the student project."""
    config.addinivalue_line(
        "markers",
        "sqlite: tests for SQLite homework tasks",
    )
    config.addinivalue_line(
        "markers",
        "psycopg: tests for PostgreSQL / psycopg homework tasks",
    )
    config.stash[BLOCKS] = discover_homework_blocks(
        testing_directory=Path(__file__).parent,
        project_root=Path(config.invocation_params.dir),
    )
    config.stash[IGNORED_BLOCKS] = set()


def pytest_ignore_collect(
    collection_path: Path,
    config: pytest.Config,
) -> bool | None:
    path = collection_path.resolve()

    for block in config.stash[BLOCKS]:
        if block.is_unstarted and path.is_relative_to(block.test_directory.resolve()):
            config.stash[IGNORED_BLOCKS].add(block.identifier)
            return True

    return None


def pytest_terminal_summary(
    terminalreporter: pytest.TerminalReporter,
    config: pytest.Config,
) -> None:
    ignored = config.stash[IGNORED_BLOCKS]
    ignored_blocks = [
        block for block in config.stash[BLOCKS] if block.identifier in ignored
    ]
    if not ignored_blocks:
        return

    terminalreporter.section("unstarted homework blocks")
    for block in ignored_blocks:
        terminalreporter.write_line(f"{block.identifier}: {block.status.value}")

    if all(block.is_unstarted for block in config.stash[BLOCKS]):
        terminalreporter.write_line("No homework started")


def pytest_sessionfinish(
    session: pytest.Session,
    exitstatus: int | pytest.ExitCode,
) -> None:
    if exitstatus != pytest.ExitCode.NO_TESTS_COLLECTED:
        return

    config = session.config
    ignored = config.stash[IGNORED_BLOCKS]
    if not ignored:
        return

    blocks = config.stash[BLOCKS]
    all_blocks_unstarted = bool(blocks) and all(block.is_unstarted for block in blocks)
    marker_expression = config.getoption("markexpr").strip()
    selected_unstarted_marker = marker_expression in {
        block.identifier.split("_", maxsplit=2)[-1]
        for block in blocks
        if block.identifier in ignored
    }
    if all_blocks_unstarted or selected_unstarted_marker:
        session.exitstatus = pytest.ExitCode.OK
