# Snowflake DEV resource proposal

**M0.2 · 2026-12-19 · Stage A complete · Stage B pending · No provisioning authorized**

## Decision needed now

Confirm the edition and rate card privately. The owner confirmed a paid DEV account and approved Stage A only. [Stage A evidence](evidence/M0.2-snowflake.md) confirms Azure Japan East. The session selected a different warehouse and had no active database or schema. Do not repurpose that warehouse. No account upgrade is proposed. Do not share a password, token, key or connection string.

**Stage A — metadata only, completed once.** One session, two statements, no retries. The [preflight file](../../database/bootstrap/00_preflight.sql) checks session context and Cortex routing. No warehouse workload was requested. Account-level cloud services accounting still applies. Repeating this check requires a new approval.

**Stage B — separate approval.** After Stage A, confirm the exact account, region, `JLPT_DEV`, administrative operator, rate card, duration, acceptable spend including storage, notification recipient and cleanup owner. Review [the bootstrap runbook](../../database/bootstrap/README.md) and [ADR-0002](../adr/0002-snowflake-dev.md) before any DDL, grant, identity or quota change. Stage A does not authorize Stage B.

## Proposed inventory

| Resource | Why it is needed | Boundary |
| --- | --- | --- |
| Existing paid Snowflake DEV account | Test enforced transactional constraints on Hybrid Tables | Use the confirmed Azure Japan East location. No new account, upgrade or region change. |
| Permanent `JLPT_DEV` | Isolate the development data and its grants | Only synthetic data. Permanent APP, CONTENT, AI, ANALYTICS, OPS and SECURITY schemas separate ownership and access. |
| `JLPT_APP_DEV_WH` | Execute one bounded migration and smoke workload at a time | One standard Gen1 X-Small, initially suspended, auto-resume, 60 s idle suspend, queue timeout 5 s and statement timeout 30 s. |
| `JLPT_APP_DEV_RM` | Alert and stop unintended warehouse use | Proposed one-credit monthly quota with alerts at 50%, graceful suspension at 75% and immediate suspension at 90%. Operator must verify notification delivery. |
| Admin, migrator and API roles plus dedicated API service identity | Keep object ownership, schema changes and runtime access separate | Operator-controlled key pair. No application admin rights. Defer worker, developer and analyst grants until needed. |
| Later M0.3 tables | Four Hybrid Tables for users, identities, preferences and saves. Standard tables for fixtures, migration history and AI evaluations. | Separate migration approval after schema review. No model calls required. |

Defer batch compute, new Azure resources, cross-region inference, benchmarking and Cortex usage. An existing warehouse could avoid another object, but its shared usage, inherited settings and wider permissions would undermine isolated cost and latency measurements.

## Cost and stop conditions

The proposed Gen1 X-Small rate is 1 credit per running hour with a 60-second minimum on each start. One start with ten minutes of work and one minute of idle time would use about **0.183 warehouse credits**. Multiply by the actual contracted price per credit. Repeated resumes increase the minimum. This is an illustration, not a quote or an approved budget. [Warehouse billing](https://docs.snowflake.com/en/user-guide/warehouses-overview)

For an initial validation window, propose one operator, one session at a time, one start, at most ten minutes of work, at most 20 smoke queries, zero retries and no load test. End at the first limit, unexpected object, identity mismatch, timeout or error. Stop clients first, cancel outstanding work if needed, suspend the dedicated warehouse and confirm suspended state. Reserve a separate window for repeat validation if necessary.

Storage persists after suspension. Row-store storage and retained history have separate rates. Cloud services can add cost. Monitor thresholds can lag and do not cover storage, serverless or AI. Review warehouse metering, database storage history including hybrid bytes, and account billing after reporting lag. Retain no raw account exports in Git. A strict all-in currency cap cannot be guaranteed by a warehouse monitor. If the owner requires a guarantee, keep the run offline. [Hybrid costs](https://docs.snowflake.com/en/user-guide/tables-hybrid-cost) · [Monitor scope](https://docs.snowflake.com/en/user-guide/resource-monitors)

At the end of the approved window, record remaining objects, storage, actual credits and any pending metering. Disable further workload access through the approved operator if included in scope. Deletion, account upgrades, subsequent migrations, benchmarks and AI runs each require their own approval. No automatic teardown of persistent data.
