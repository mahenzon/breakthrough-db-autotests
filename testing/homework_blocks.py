import ast
from dataclasses import dataclass
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path

TEST_DIRECTORY_PREFIX = "test_"


class BlockStatus(Enum):
    STARTED = "started"
    MISSING = "solution is missing"
    UNTOUCHED = "starter solution is untouched"


@dataclass(frozen=True)
class HomeworkBlock:
    identifier: str
    test_directory: Path
    solution_module: str
    solution_path: Path
    status: BlockStatus

    @property
    def marker(self) -> str:
        return self.identifier.split("_", maxsplit=2)[-1]

    @property
    def is_unstarted(self) -> bool:
        return self.status in {BlockStatus.MISSING, BlockStatus.UNTOUCHED}


def derive_block_identifier(test_directory: Path) -> str:
    return test_directory.name.removeprefix(TEST_DIRECTORY_PREFIX)


def classify_solution(solution_path: Path) -> BlockStatus:
    if not solution_path.exists():
        return BlockStatus.MISSING

    try:
        module = ast.parse(solution_path.read_text(encoding="utf-8"))
    except OSError, SyntaxError, UnicodeError:
        return BlockStatus.STARTED

    functions = [
        node
        for node in module.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    ]
    if functions and all(_is_untouched(function) for function in functions):
        return BlockStatus.UNTOUCHED

    return BlockStatus.STARTED


def discover_homework_blocks(
    testing_directory: Path,
    project_root: Path,
) -> tuple[HomeworkBlock, ...]:
    blocks = []
    for test_directory in sorted(testing_directory.glob("test_hw_*")):
        if not test_directory.is_dir():
            continue

        identifier = derive_block_identifier(test_directory)
        solution_path = project_root / "solutions" / f"{identifier}.py"
        blocks.append(
            HomeworkBlock(
                identifier=identifier,
                test_directory=test_directory,
                solution_module=f"solutions.{identifier}",
                solution_path=solution_path,
                status=classify_solution(solution_path),
            ),
        )

    return tuple(blocks)


def _is_untouched(function: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    body = function.body
    if body and isinstance(body[0], ast.Expr):
        value = body[0].value
        if isinstance(value, ast.Constant) and isinstance(value.value, str):
            body = body[1:]

    if len(body) != 1 or not isinstance(body[0], ast.Raise):
        return False

    raised = body[0].exc
    if isinstance(raised, ast.Call):
        if raised.args or raised.keywords:
            return False
        raised = raised.func

    return (
        isinstance(raised, ast.Name)
        and raised.id == "NotImplementedError"
        and body[0].cause is None
    )
