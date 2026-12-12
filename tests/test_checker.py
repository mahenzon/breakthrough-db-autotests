import json
from pathlib import Path

import pytest

from testing.homework_blocks import BlockStatus
from testing.homework_blocks import classify_solution

pytest_plugins = ["pytester"]

STUB = 'def example():\n    """Instructions."""\n    raise NotImplementedError()\n'


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        (STUB, BlockStatus.UNTOUCHED),
        ("# A comment\n" + STUB + "def helper(): return 1", BlockStatus.STARTED),
        ("", BlockStatus.STARTED),
        ("def broken(:", BlockStatus.STARTED),
    ],
)
def test_solution_status(tmp_path: Path, source: str, expected: BlockStatus) -> None:
    solution = tmp_path / "homework.py"
    solution.write_text(source)
    assert classify_solution(solution) == expected


def test_unstarted_homework_produces_no_coverage(pytester: pytest.Pytester) -> None:
    solutions = pytester.mkpydir("solutions")
    (solutions / "hw_01_sqlite.py").write_text(STUB)
    result = pytester.runpytest_subprocess(
        "--pyargs",
        "testing",
        "--cov=solutions",
        "--cov-report=html",
    )
    assert result.ret == pytest.ExitCode.OK
    result.stdout.fnmatch_lines(
        [
            "*hw_01_sqlite: starter solution is untouched*",
            "*hw_02_psycopg: solution is missing*",
            "*No homework started*",
        ]
    )
    assert not (pytester.path / "htmlcov").exists()


def test_no_solutions_directory_is_a_setup_error(pytester: pytest.Pytester) -> None:
    result = pytester.runpytest_subprocess("--pyargs", "testing")
    assert result.ret == pytest.ExitCode.USAGE_ERROR
    result.stderr.fnmatch_lines(["*Missing solutions directory*"])


def test_selecting_unstarted_homework_skips_broken_module(
    pytester: pytest.Pytester,
) -> None:
    solutions = pytester.mkpydir("solutions")
    (solutions / "hw_01_sqlite.py").write_text("def broken(:")
    result = pytester.runpytest_subprocess("--pyargs", "testing", "-m", "psycopg")
    assert result.ret == pytest.ExitCode.OK
    result.stdout.fnmatch_lines(["*hw_02_psycopg: solution is missing*"])

    result = pytester.runpytest_subprocess("--pyargs", "testing", "-m", "sqlite")
    assert result.ret == pytest.ExitCode.INTERRUPTED
    result.stdout.fnmatch_lines(["*SyntaxError*"])


@pytest.mark.parametrize(
    ("postgres", "args"),
    [(STUB, []), ("def broken(:", ["-m", "sqlite"])],
)
def test_failed_homework_reports_only_participating_modules(
    pytester: pytest.Pytester,
    postgres: str,
    args: list[str],
) -> None:
    solutions = pytester.mkpydir("solutions")
    (solutions / "hw_01_sqlite.py").write_text("def create_tables(cur, *, drop): pass")
    (solutions / "hw_02_psycopg.py").write_text(postgres)
    result = pytester.runpytest_subprocess(
        "--pyargs",
        "testing",
        *args,
        "-k",
        "creates_required_tables",
        "--cov=solutions",
        "--cov-report=json",
        "--cov-report=html",
    )
    assert result.ret == pytest.ExitCode.TESTS_FAILED
    result.assert_outcomes(failed=1)
    report = json.loads((pytester.path / "coverage.json").read_text())
    assert {Path(path).name for path in report["files"]} == {"hw_01_sqlite.py"}
    assert (pytester.path / "htmlcov" / "index.html").is_file()
