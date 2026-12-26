from pathlib import Path

import pytest

pytest_plugins = ["pytester"]


@pytest.mark.parametrize(
    ("args", "alias", "reason"),
    [
        ([], "synthetic", "live DEV tests require --run-live"),
        (["--run-live"], " ", "missing JLPT_SNOWFLAKE_DEV_CONNECTION"),
        (["--run-live"], "synthetic", None),
    ],
)
def test_live_gate(
    pytester: pytest.Pytester,
    monkeypatch: pytest.MonkeyPatch,
    args: list[str],
    alias: str,
    reason: str | None,
) -> None:
    """Use a synthetic marked function to exercise collection without a connection."""
    monkeypatch.setenv("JLPT_SNOWFLAKE_DEV_CONNECTION", alias)
    source = Path(__file__).resolve().parents[1] / "conftest.py"
    pytester.makeconftest(source.read_text(encoding="utf-8"))
    pytester.makeini("[pytest]\nmarkers = live: synthetic gate check")
    pytester.makepyfile(
        """
        import pytest
        @pytest.mark.live
        def test_synthetic():
            pass
        """
    )
    result = pytester.runpytest_subprocess("-q", "-rs", *args)
    if reason is None:
        result.assert_outcomes(passed=1)
    else:
        result.assert_outcomes(skipped=1)
        result.stdout.fnmatch_lines([f"*{reason}*"])
