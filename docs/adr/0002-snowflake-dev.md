# ADR-0002 — Snowflake DEV ownership and migration boundaries

**Proposed** · 2026-12-19 · M0.2 · Supersedes none

## Context and decision

The [metadata check](../milestones/evidence/M0.2-snowflake.md) confirmed Azure Japan East. Keep the existing paid DEV account subject to owner confirmation of rates and limits. Create a dedicated permanent database and one monitored, initially suspended warehouse only after [approval](../milestones/snowflake-dev-proposal.md). An existing shared warehouse would mix cost attribution and operating policies. A separate batch warehouse would have no current workload.

Separate administrative bootstrap from forward migrations and API sessions. Managed access centralizes object grants with the schema owner or security administrator. The migrator owns its tables but receives no general grant-management authority. Hybrid Tables use the schema CREATE TABLE privilege. [Access control](https://docs.snowflake.com/en/user-guide/security-access-control-configure) · [Hybrid table privileges](https://docs.snowflake.com/en/sql-reference/sql/create-hybrid-table)

| Role | Proposed access | Exclusions |
| --- | --- | --- |
| JLPT_ADMIN | Database USAGE and CREATE SCHEMA, owns project schemas and reviews explicit object grants | No runtime assignment or account administration |
| JLPT_MIGRATOR | Warehouse and database USAGE, schema USAGE and CREATE TABLE in APP, CONTENT, OPS and AI, owns its migration objects | No user management or warehouse operation |
| JLPT_API | Warehouse and database USAGE, schema USAGE on APP and CONTENT | No DDL, ownership, future grants, role inheritance from other project roles or rights to OPS, AI, SECURITY or ANALYTICS |
| JLPT_WORKER | Deferred, no role or identity yet | No learner history or write rights by default |
| JLPT_ANALYST | Deferred, consider aggregate views only | No raw private rows or writes |
| JLPT_DEVELOPER | Deferred, individual synthetic DEV access by approval | No impersonation of the API identity |

Only bootstrap operators use system roles. SYSADMIN owns the database and inherits the three project roles. SECURITYADMIN handles role grants. ACCOUNTADMIN creates the resource monitor and monitored warehouse. Do not give service users any administrative role. Review PUBLIC grants and effective role inheritance before assignment.

After migrations, review named grants individually. The API needs identity lookup and first-login inserts, preference reads and updates, fixture reads and owner-filtered saved item reads, inserts and deletes. No blanket future grants. Shared credentials cannot enforce per-user ownership. Server-derived user IDs, scoped SQL and two-user negative tests remain mandatory.

A separate account per environment would improve isolation at higher administrative cost. Revisit before production. The [runbook](../../database/bootstrap/README.md) covers recovery and key custody. No paid provisioning, storage decision or cross-region AI routing is accepted by this ADR.
