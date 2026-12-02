import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--require-binary",
        action="append",
        default=[],
        help="Binary that must be on PATH. Repeatable.",
    )
