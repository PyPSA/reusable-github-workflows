import shutil
from pathlib import Path

import fixture_pkg
import pytest


def test_imported_from_installed_wheel() -> None:
    # Fails if the package is imported from the source tree instead of the built wheel.
    assert "site-packages" in Path(fixture_pkg.__file__).parts


def test_required_binaries_on_path(request: pytest.FixtureRequest) -> None:
    names = request.config.getoption("--require-binary")
    if not names:
        pytest.skip("no --require-binary given")
    for name in names:
        assert shutil.which(name), f"{name} not on PATH"
