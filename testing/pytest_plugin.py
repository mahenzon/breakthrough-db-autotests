from collections.abc import Generator  # noqa: TC003 - pluggy inspects hook annotations.
from pathlib import Path

import pytest

from testing.homework_blocks import HomeworkBlock
from testing.homework_blocks import discover_homework_blocks

BLOCKS = pytest.StashKey[tuple[HomeworkBlock, ...]]()
SELECTED = pytest.StashKey[tuple[HomeworkBlock, ...]]()
IGNORED_BLOCKS = pytest.StashKey[set[str]]()


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addini("homework_root", "Directory containing solutions", default=".")


@pytest.hookimpl(wrapper=True, tryfirst=True)
def pytest_load_initial_conftests(early_config: pytest.Config) -> Generator[None]:
    """Choose homework before pytest-cov starts and before importing solutions."""
    options = early_config.known_args_namespace
    project_root = early_config.rootpath / early_config.getini("homework_root")
    blocks = discover_homework_blocks(
        testing_directory=Path(__file__).parent,
        project_root=project_root,
    )
    marker = options.markexpr.strip()
    # Only preselect an exact homework marker. Let pytest handle expressions.
    selected = tuple(block for block in blocks if block.marker == marker) or blocks
    early_config.stash[BLOCKS] = blocks
    early_config.stash[SELECTED] = selected
    early_config.stash[IGNORED_BLOCKS] = set()

    targets = options.file_or_dir or early_config.getini("testpaths")
    if "testing" in targets:
        if not (project_root / "solutions").is_dir():
            msg = "Missing solutions directory. Run from the homework project root."
            raise pytest.UsageError(msg)
        sources = getattr(options, "cov_source", None) or []
        if "solutions" in sources:
            options.cov_source = [s for s in sources if s != "solutions"] + [
                block.solution_module for block in selected if not block.is_unstarted
            ]
    yield


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "sqlite: tests for SQLite homework tasks")
    config.addinivalue_line("markers", "psycopg: tests for PostgreSQL homework tasks")


def pytest_ignore_collect(
    collection_path: Path,
    config: pytest.Config,
) -> bool | None:
    for block in config.stash[BLOCKS]:
        if not collection_path.is_relative_to(block.test_directory):
            continue
        if block not in config.stash[SELECTED]:
            return True
        if block.is_unstarted:
            config.stash[IGNORED_BLOCKS].add(block.identifier)
            return True

    return None


def pytest_terminal_summary(
    terminalreporter: pytest.TerminalReporter,
    config: pytest.Config,
) -> None:
    ignored = config.stash[IGNORED_BLOCKS]
    if not ignored:
        return

    terminalreporter.section("unstarted homework blocks")
    for block in config.stash[SELECTED]:
        if block.identifier in ignored:
            terminalreporter.write_line(f"{block.identifier}: {block.status.value}")

    if all(block.is_unstarted for block in config.stash[SELECTED]):
        terminalreporter.write_line(
            "No homework started. Implement a function in solutions/ and run again.",
        )


def pytest_sessionfinish(
    session: pytest.Session,
    exitstatus: int | pytest.ExitCode,
) -> None:
    if exitstatus != pytest.ExitCode.NO_TESTS_COLLECTED:
        return

    config = session.config
    selected = config.stash[SELECTED]
    marker = config.getoption("markexpr").strip()
    if marker and not any(block.marker == marker for block in selected):
        return
    if config.stash[IGNORED_BLOCKS] and all(block.is_unstarted for block in selected):
        session.exitstatus = pytest.ExitCode.OK
