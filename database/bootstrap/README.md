# DEV bootstrap runbook · M0.2

**Draft. Only the Stage A metadata check has run.** See the [proposal and approval limits](../../docs/milestones/snowflake-dev-proposal.md), [role matrix](../../docs/adr/0002-snowflake-dev.md) and [evidence](../../docs/milestones/evidence/M0.2-snowflake.md). Do not run later steps under Stage A approval.

## Stage A · context only

From the repository root with Snow CLI 3.36.0, use the confirmed profile name in a private terminal. Keep raw output private. The first run used the equivalent of this command. A repeat needs a new window.

```powershell
snow sql --connection $DevProfile --filename database/bootstrap/00_preflight.sql --format JSON --enable-templating NONE
```

Confirm organization, account name, locator, region, role, database, schema and warehouse against the owner's intended DEV context. A selected warehouse does not prove it is running. Never use an existing profile's warehouse for project workloads by default. Verify billing and edition with the account owner separately.

## Offline review

```powershell
uv run --locked --all-packages pytest -q tests/test_bootstrap.py
```

Review the SQL with the designated administrators. This test checks text invariants only. Snowflake compilation, effective privileges and billing require separate live checks.

## Stage B · proposed operator sequence

Use dedicated operator profiles. Do not elevate the provisioned user. Before each file, reconfirm target and approval, disable secondary roles, inspect session context and review the exact proposed changes against current state. Check for collisions with existing objects, ownership, grants to PUBLIC, inherited roles and existing future grants. Stop on any unrelated name, elevated service access, active warehouse or unexpected context. Ensure a named account administrator has enabled notifications and verified email in Snowsight.

Copy [target.example.sql](target.example.sql) to ignored `database/bootstrap/target.local.sql` privately. Supply the expected organization, account name and locator from the approved inventory as SQL string literals and the exact lowercase stage stem below. Use only known identifiers containing letters, digits, underscores or hyphens. Never derive expected values from the active session. Never include secrets. Empty or missing expectations fail closed. Run one stage per session with the matching primary role and no secondary roles.

| Stage stem | Primary role | Verify before proceeding |
| --- | --- | --- |
| `01_roles` | SECURITYADMIN | Review `SHOW GRANTS OF ROLE` and `SHOW GRANTS TO ROLE` for each new role. No workload can inherit admin or migrator rights. |
| `02_database` | SYSADMIN | `SHOW DATABASES LIKE 'JLPT_DEV'` shows the exact permanent database and expected owner. Validate name exactly because underscores are LIKE wildcards. |
| `03_schemas` | JLPT_ADMIN | Requires an approved operator assignment. `SHOW SCHEMAS IN DATABASE JLPT_DEV` shows six permanent managed schemas owned by JLPT_ADMIN in addition to built-in schemas. |
| `04_compute` | ACCOUNTADMIN | Confirm no conflicting monitor first. Verify `SHOW RESOURCE MONITORS`, `SHOW WAREHOUSES LIKE 'JLPT_APP_DEV_WH'` and `SHOW PARAMETERS IN WAREHOUSE JLPT_APP_DEV_WH` against every setting in [04_compute.sql](04_compute.sql). Require suspended state, attached monitor and enabled notifications. |
| `05_access` | SECURITYADMIN | Recheck effective grants, including PUBLIC. The API has only the four project USAGE grants. The migrator can create tables only in APP, CONTENT, OPS and AI among project schemas. |

Example for the role stage only, after specific authorization. Use the corresponding fixed file and primary role for each subsequent stage. Snow CLI processes repeated filenames in order in one session.

```powershell
snow sql --connection $OperatorProfile --role SECURITYADMIN --enable-templating NONE --filename database/bootstrap/target.local.sql --filename database/bootstrap/01_roles.sql
```

All object names are fixed. No application table is created by bootstrap. `IF NOT EXISTS` preserves existing objects but cannot repair configuration drift. Serialize changes with one operator. Capture sanitized postconditions after each step and compare again on an approved reapply. DDL can commit independently. On failure, stop, inspect actual state and resolve drift through a reviewed forward change before resuming. Do not reset the database.

## Service identity and smoke test · separately gated

1. Have the approved identity administrator verify the proposed service name is unused. Generate a dedicated encrypted PKCS#8 RSA key pair outside the repository under the service owner's control. Keep the private key and passphrase in separate protected storage. Only the public key reaches Snowflake. Follow [Snowflake key-pair authentication](https://docs.snowflake.com/en/user-guide/key-pair-auth).
2. Prepare a reviewed user migration with `TYPE = SERVICE`, a verified public key, default role `JLPT_API`, no password and only the JLPT_API role assignment. Do not reuse the developer profile. Compare the registered fingerprint privately. For rotation, register a second public key, verify it, switch the client and retire the old key only with explicit approval.
3. Configure a separate local Snow CLI connection with that key, role `JLPT_API`, database `JLPT_DEV`, schema `APP` and warehouse `JLPT_APP_DEV_WH`. Under an approved window, use the following metadata smoke test. Confirm every field of the result privately.

```powershell
snow sql --connection $ApiProfile --role JLPT_API --database JLPT_DEV --schema APP --warehouse JLPT_APP_DEV_WH --enable-templating NONE --filename database/bootstrap/06_api_smoke.sql
```

4. As the approved security operator, inspect `SHOW GRANTS TO USER JLPT_API_DEV_SVC`, inherited roles, PUBLIC, database and schema grants and future grants. Require no ownership, grant option, CREATE privilege, admin role, migrator role or access to other private objects. Do not infer denials solely from a partial view. Record effective privilege checks before any app use. Table-level checks follow M0.3.

## Stop and recovery

The operator enforces the [window and budget](../../docs/milestones/snowflake-dev-proposal.md) independently of monitor alerts. Stop clients to prevent auto-resume. For an approved emergency stop only on the verified dedicated warehouse, cancel outstanding statements with `ALTER WAREHOUSE JLPT_APP_DEV_WH ABORT ALL QUERIES` if necessary, then `ALTER WAREHOUSE JLPT_APP_DEV_WH SUSPEND` if running. Verify suspended state, review usage after metering settles and report retained storage. No drops, revocations, key changes or future workloads are implicit.

[Warehouse options](https://docs.snowflake.com/en/sql-reference/sql/create-warehouse) · [Monitor settings](https://docs.snowflake.com/en/sql-reference/sql/create-resource-monitor) · [Snow CLI SQL](https://docs.snowflake.com/en/developer-guide/snowflake-cli/command-reference/sql-commands/sql)
