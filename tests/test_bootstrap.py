"""Static safety regressions only. These checks do not validate Snowflake execution."""

import re
from pathlib import Path

import pytest

BOOTSTRAP = Path(__file__).resolve().parents[1] / "database" / "bootstrap"
STAGES = {
    "01_roles": "SECURITYADMIN",
    "02_database": "SYSADMIN",
    "03_schemas": "JLPT_ADMIN",
    "04_compute": "ACCOUNTADMIN",
    "05_access": "SECURITYADMIN",
}


def sql(stage: str) -> str:
    text = (BOOTSTRAP / f"{stage}.sql").read_text(encoding="utf-8")
    return " ".join(re.sub(r"--[^\n]*", "", text).split()).upper()


def test_preflight_only_reads_session_metadata() -> None:
    assert sql("00_preflight") == (
        "SELECT CURRENT_ORGANIZATION_NAME(), CURRENT_ACCOUNT_NAME(), CURRENT_ACCOUNT(), "
        "CURRENT_REGION(), CURRENT_ROLE(), CURRENT_DATABASE(), CURRENT_SCHEMA(), "
        "CURRENT_WAREHOUSE(); SHOW PARAMETERS LIKE 'CORTEX_ENABLED_CROSS_REGION' IN ACCOUNT;"
    )
    assert sql("target.example").count("= '';") == 4


@pytest.mark.parametrize(("stage", "role"), STAGES.items())
def test_guards_precede_ddl(stage: str, role: str) -> None:
    source = sql(stage)
    guard, body = source.split("RAISE WRONG_CONTEXT; END IF;")
    assert guard.startswith("USE SECONDARY ROLES NONE; EXECUTE IMMEDIATE $$")
    assert not re.search(r"\b(CREATE|GRANT|ALTER|DROP|REVOKE)\b", guard)
    for key, expected in {
        "CURRENT_ORGANIZATION_NAME()": "$JLPT_EXPECTED_ORG",
        "CURRENT_ACCOUNT_NAME()": "$JLPT_EXPECTED_ACCOUNT",
        "CURRENT_ACCOUNT()": "$JLPT_EXPECTED_LOCATOR",
        "CURRENT_REGION()": "'AZURE_JAPANEAST'",
        "CURRENT_ROLE()": f"'{role}'",
        "$JLPT_APPROVED_STAGE": f"'{stage.upper()}'",
    }.items():
        assert f"NOT EQUAL_NULL({key}, {expected})" in guard
    assert guard.count(" OR NOT EQUAL_NULL") == 5
    assert not re.search(r"\b(DROP|REPLACE|TRUNCATE|REVOKE|ALTER|DELETE|RESUME)\b", body)
    assert "EXECUTE IMMEDIATE" not in body
    for statement in body.strip().split(";"):
        if statement.strip().startswith("CREATE "):
            assert " IF NOT EXISTS " in statement


def test_managed_schemas_and_compute_limits() -> None:
    assert "CREATE DATABASE IF NOT EXISTS JLPT_DEV " in sql("02_database")
    schemas = re.findall(
        r"CREATE SCHEMA IF NOT EXISTS JLPT_DEV\.(\w+) WITH MANAGED ACCESS;", sql("03_schemas")
    )
    assert sorted(schemas) == ["AI", "ANALYTICS", "APP", "CONTENT", "OPS", "SECURITY"]
    compute = sql("04_compute")
    assert compute.count("CREATE WAREHOUSE") == 1
    for setting in (
        "CREDIT_QUOTA = 1 FREQUENCY = MONTHLY",
        "ON 50 PERCENT DO NOTIFY",
        "ON 75 PERCENT DO SUSPEND",
        "ON 90 PERCENT DO SUSPEND_IMMEDIATE",
        "GENERATION = '1' WAREHOUSE_SIZE = XSMALL",
        "INITIALLY_SUSPENDED = TRUE AUTO_SUSPEND = 60 AUTO_RESUME = TRUE",
        "RESOURCE_MONITOR = JLPT_APP_DEV_RM",
        "STATEMENT_QUEUED_TIMEOUT_IN_SECONDS = 5 STATEMENT_TIMEOUT_IN_SECONDS = 30",
    ):
        assert setting in compute


def test_api_grant_allowlist() -> None:
    grants = []
    for stage in STAGES:
        grants.extend(re.findall(r"GRANT [^;]+ TO ROLE JLPT_API;", sql(stage)))
    assert sorted(grants) == [
        f"GRANT USAGE ON {target} TO ROLE JLPT_API;"
        for target in (
            "DATABASE JLPT_DEV",
            "SCHEMA JLPT_DEV.APP",
            "SCHEMA JLPT_DEV.CONTENT",
            "WAREHOUSE JLPT_APP_DEV_WH",
        )
    ]
    assert "SHOW GRANTS TO ROLE JLPT_API;" in sql("06_api_smoke")
