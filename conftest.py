"""Gate live fixtures before pytest starts test setup."""

import os

import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption("--run-live", action="store_true", help="Opt in to approved DEV tests")


def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    if not config.getoption("--run-live"):
        reason = "live DEV tests require --run-live"
    elif not os.getenv("JLPT_SNOWFLAKE_DEV_CONNECTION", "").strip():
        reason = "missing JLPT_SNOWFLAKE_DEV_CONNECTION"
    else:
        return

    for item in items:
        if item.get_closest_marker("live") is not None:
            item.add_marker(pytest.mark.skip(reason=reason))
