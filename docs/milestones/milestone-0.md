# Milestone 0 — Foundation and Feasibility

**ID:** M0  
**Status:** IN_PROGRESS (M0.1 verified, M0.2 live work blocked)  
**Revision:** 0.1 — 2026-12-13  
**Prerequisites:** [Project definition](../../README.md), [Agent instructions](../../AGENTS.md)  
**Next milestone:** M1 — Content and lexical data foundation (provisional)

## 1. Objective and operating instructions

Deliver a reproducible, authenticated vertical slice of the JLPT Platform and gather enough evidence to decide whether Snowflake Hybrid Tables are viable for the application's operational state, and which AI providers are suitable for Japanese learning tasks. Establish the engineering foundation before building full learning features. This is not a production launch.

Read the root README and AGENTS.md, inspect the repository, select the next eligible task ID, implement its deliverables, run its checks and update the status with evidence. Do not mark a task complete solely because a script or configuration exists. `DONE` requires the acceptance criteria to be satisfied. `BLOCKED` requires a stated reason and next action. `IN_PROGRESS` indicates actual work, not intent. `NOT_STARTED` indicates no verified progress.

**Default operating mode:** local/mock, synthetic data, no billable services. Account creation, live cloud execution, model calls, deployment and destructive operations require explicit owner approval, as defined in AGENTS.md. A missing paid account blocks live tests, not local implementation. Work on independent tasks while a dependency is blocked, but do not close the milestone without evidence or an approved exception.

### Exit deliverables

- Reproducible monorepo, dependency locks, environment configuration, local setup and CI.
- Snowflake bootstrap, role/grant definitions, schema migrations, synthetic seeds and secure service authentication.
- FastAPI API and Expo web client with real OIDC login, preferences and private saved items.
- Live Snowflake latency, correctness, isolation, concurrency and cost report; approved storage decision.
- AI provider adapter, representative Japanese-language evaluation corpus and evidence-based provider decision.
- Approved DEV deployment, health/monitoring, cost controls, cleanup and milestone review.

## 2. Task index and dependencies

| Phase | Scope | Dependencies | Planning estimate | Status |
| --- | --- | --- | --- | --- |
| M0.1 | Development environment and repository | None | 2–3 h | DONE |
| M0.2 | Snowflake infrastructure | M0.1 | 3–5 h | BLOCKED |
| M0.3 | Database foundation | M0.2 scripts; live validation needs live M0.2 | 3–5 h | NOT_STARTED |
| M0.4 | Backend foundation | M0.1; M0.3 contracts, live persistence needs live M0.3 | 4–6 h | NOT_STARTED |
| M0.5 | Authentication and authorization | M0.4; provider approval | 4–8 h | NOT_STARTED |
| M0.6 | Frontend foundation | M0.4 API contract; M0.5 for real login | 4–6 h | NOT_STARTED |
| M0.7 | Snowflake benchmarks | Live M0.2–0.5 | 4–8 h | NOT_STARTED |
| M0.8 | AI provider evaluation | M0.1, M0.4 contracts; approved provider access for live calls | 4–8 h | NOT_STARTED |
| M0.9 | Cloud deployment and review | M0.1–0.8 gates | 4–6 h | NOT_STARTED |

Estimated total: **32–55 hours of engineering effort**, excluding owner review, account setup delays, extended learning or unexpected compatibility work. These are planning estimates from the previous milestone outline, not commitments. Parallel work is possible when interfaces are defined; do not confuse mock completion with live completion.

```mermaid
flowchart TD
  A[M0.1 Repository] --> B[M0.2 Snowflake infra]
  B --> C[M0.3 Schema]
  A --> D[M0.4 API mock foundation]
  C --> D
  D --> E[M0.5 Authentication]
  D --> F[M0.6 Client]
  E --> F
  E --> G[M0.7 Snowflake benchmarks]
  C --> G
  D --> H[M0.8 AI evaluation]
  F --> I[M0.9 Deployment and review]
  G --> I
  H --> I
```

## 3. Preparation and owner-controlled inputs

### 3.1 Local tools

Check installed versions first; install only missing tools. Suggested commands are probes, not a verified build script. On Windows use PowerShell or WSL2 consistently and document which environment is used. Avoid mixing Windows and WSL package caches, paths or virtual environments. Git, GitHub CLI, Azure CLI and Docker/WSL2 were marked in the preceding informal checklist, but versions and functionality still need verification.

| Tool | Version policy / probe | Purpose |
| --- | --- | --- |
| Git | `git --version` | Source control |
| GitHub CLI | `gh --version` | Repository and PR tooling |
| Python | `python --version` or `py -3.12 --version` | Prefer 3.12; confirm connector and SDK support |
| uv | `uv --version` | Python runtime/dependencies |
| Node.js | `node --version` | Supported LTS compatible with selected Expo SDK |
| pnpm | `pnpm --version` | Pin compatible package manager in repository |
| Docker | `docker version`, `docker compose version` | Local container build/deployment parity |
| WSL2 | `wsl --status` (Windows) | Optional consistent Linux dev environment |
| Azure CLI | `az version` | Azure administration |
| Snowflake CLI | `snow --version` | Bootstrap/migration tooling |
| Editor | Cursor, VS Code or equivalent | Development |
| API client | Bruno, Postman or curl (optional) | Manual API checks |

Android Studio/native emulators are optional and deferred. No need to configure app store accounts for M0.

### 3.2 Accounts and decisions

| Input | Required for | Owner action / constraint |
| --- | --- | --- |
| GitHub repository | M0.1 | Choose repository owner/name and visibility; default private. |
| Snowflake account | M0.2 live | Confirm account, cloud, region, edition and billing. Trial accounts cannot use Hybrid Tables. Paid upgrade requires approval. |
| Azure subscription | M0.9; possibly M0.5 | Confirm personal/approved subscription; isolate a DEV resource group. No employer resources without authorization. |
| Identity provider | M0.5 | Approve Entra External ID customer tenant or compatible alternative; configure dev clients/API audience. |
| OpenAI API access | M0.8 live | Separate project/API credential, approved budget and model access. ChatGPT subscription is not API billing. |
| Snowflake Cortex access | M0.8 live | Verify region/model availability, privileges and cross-region/data handling policy. |
| Budget and test window | M0.2/M0.7/M0.8/M0.9 | Approve actual spend limits, maximum requests/run duration and cleanup responsibilities. |

Tentative defaults: Azure Japan East for application hosting and Snowflake on Azure in a nearby supported region (Japan East preferred if offered), Standard edition initially if required features are available, on-demand billing, X-Small warehouse, 60-second auto-suspend, auto-resume enabled. Confirm account capabilities rather than assuming the edition/region is supported. Avoid unused resources; batch warehouse and queue may remain definitions until needed. Resource monitors do not cover every service charge. No fixed monetary budget has been approved.

## 4. M0.1 — Development environment and repository

**Goal:** a reproducible clean checkout with the smallest useful application/tooling skeleton. No cloud account required.

### M0.1-T01 — Verify development environment
- [x] Run version probes from §3.1; record OS, shell, installed/missing tools and versions (no credentials).
- [x] Install or document missing tools; select a supported Expo SDK/Node combination and verify Python dependencies against the chosen runtime.
- [x] Verify Docker engine can start a local test container if available; record blocker if not. [Engine unavailable](evidence/M0.1-environment.md#docker-retry).
- **Deliverable:** `evidence/M0.1-environment.md` with tool matrix and reproducible setup instructions.
- **Accept:** required local runtimes and package managers work; optional tools clearly identified; missing prerequisites tracked.

### M0.1-T02 — Initialize monorepo and conventions
- [x] Inspect existing git state; initialize a local repository only if absent. Create private remote only with approval. Protect `main` when remote permissions permit; use feature branches.
- [x] Adopt root README, AGENTS.md and this guide. Create useful directories from project definition; do not scaffold unrelated milestones.
- [x] Choose Python workspace layout for API/shared worker code, pnpm workspace and client layout. Create manifests and pin runtime/package-manager versions. Commit lockfiles; avoid global installs of project dependencies.
- [x] Set `.gitignore` for `.env`/keys, local virtualenvs, `node_modules`, build output, local IDE files and raw benchmark outputs. Provide safe `.env.example`; no real values.
- [x] Add formatter/linter/test configuration, consistent UTF-8 files, line endings and a basic API/client smoke test. Record conventions in `docs/adr/0001-monorepo-and-tooling.md` (proposed until accepted).
- **Deliverable:** working local project skeleton, manifests, lockfiles and ADR.
- **Accept:** clean checkout installs with locked dependencies; minimal API/client checks run; secrets ignored; no extraneous architecture.

### M0.1-T03 — Establish automation and documentation
- [x] Add GitHub Actions workflow for Python lint/format/tests and client lint/typecheck/tests/build as configured; use least workflow permissions. Mock services only by default. No cloud secrets required for ordinary PRs.
- [x] Create explicit opt-in marker/flag for live integration tests; absent credentials must produce a clear skip/not-run status, not fake success.
- [x] Document exact installation/run/test commands with working directories, Windows/WSL notes and config variables in root README. Examples may include `uv sync --locked`, `uv run pytest`, `pnpm install --frozen-lockfile` and project-defined scripts after manifests exist.
- [x] Verify from a fresh checkout or equivalent isolated directory; run CI locally where practical or inspect actual remote run if authorized.
- **Deliverable:** `.github/workflows/ci.yml`, verified commands, initial evidence and ADR.
- **Accept:** reproducible local/mock setup; baseline checks green; CI definition reviewed, actual CI result recorded or marked not run. No claim of remote CI success without evidence.

**Phase gate:** developer can reproduce the skeleton and tests without cloud services; repository conventions and exact commands recorded.

## 5. M0.2 — Snowflake infrastructure

**Goal:** scripted, least-privilege DEV database environment with cost controls. Prepare scripts without paid access; live provisioning is separately gated.

### M0.2-T01 — Confirm account and feature availability
- [ ] Check current Snowflake Hybrid Table limitations, region, edition and billing. Hybrid Tables are not supported in trial accounts (see references). Confirm desired Azure region and Cortex availability separately.
- [ ] Record account locator/identifier only where safe, region, edition, billing type and approved test budget. Use non-secret aliases in tracked docs.
- [x] If trial, propose upgrade/paid account to owner; do not upgrade automatically. If blocked, continue script and mock work.
- **Deliverable:** account capability checklist and ADR-0002 context.
- **Accept:** actual approved non-trial DEV account available for live phase, or task BLOCKED with reason. No fabricated capability checks.

### M0.2-T02 — Define bootstrap, databases and warehouses
- [x] Create versioned `database/bootstrap/` scripts and parameterization for DEV. Use explicit role/database/warehouse context, safe identifiers and non-destructive repeatability. Do not use `CREATE OR REPLACE` against existing state as a reset strategy.
- [ ] Define permanent `JLPT_DEV` database and schemas `APP`, `CONTENT`, `AI`, `ANALYTICS`, `OPS`, `SECURITY` (Hybrid Tables require supported permanent database/schema types).
- [ ] Define `JLPT_APP_DEV_WH` X-Small, 60 s auto-suspend, auto-resume, initially suspended; optional `JLPT_BATCH_DEV_WH` when required. Validate actual parameters and cost trade-offs. Tag resources where practical.
- [ ] Add warehouse resource monitor/notification configuration and separate checks for uncovered serverless/AI/storage charges. Record approved compute/test ceilings, timeouts, concurrency and manual stop procedure.
- [x] Document bootstrap order, preflight, ownership and cleanup. Use explicit target verification (`CURRENT_ACCOUNT`, `CURRENT_REGION`, role/database/warehouse context) before changes.
- **Deliverable:** bootstrap SQL, configuration example, runbook and cost-control plan.
- **Accept:** scripts reviewed; intended objects and parameters verified on approved DEV account; repeat run causes no destructive changes. No live execution until authorized.

### M0.2-T03 — Roles and service identities
- [x] Design a grant matrix for `JLPT_ADMIN`, `JLPT_MIGRATOR`, `JLPT_API`, `JLPT_WORKER`, `JLPT_ANALYST`, `JLPT_DEVELOPER`. Separate object ownership/migrations from workload execution. Explicitly grant only required USAGE/SELECT/DML; review future grants and managed-access behavior if used.
- [ ] Establish dedicated API identity with key-pair auth or approved workload identity, worker identity only when needed. Generate/store private keys outside repo; register public key using authorized administration; document rotation without revealing keys.
- [ ] Ensure API cannot create/drop schema objects or assume admin roles; analyst cannot write private state. Do not give worker broad read access simply for future convenience. App-level ownership is still required under shared service role.
- [ ] Test connectivity using Snowflake CLI/connector and least-privilege role. Verify negative permissions with a disposable DEV fixture or safe privilege checks.
- **Deliverable:** grant matrix, service-identity setup instructions, secure connection smoke test and sanitized evidence.
- **Accept:** authorized workload identity connects with intended role; forbidden grants/actions denied; no secrets committed; administrative role not used by app.

**Phase gate:** DEV objects, roles, secure identity and budget controls exist and are verified, or live phase is explicitly blocked. Bootstrap instructions are reproducible and reviewed.

## 6. M0.3 — Database foundation

**Goal:** minimal durable schema for identity, preferences, saved items and synthetic reading fixtures. Model only the vertical slice.

### M0.3-T01 — Specify initial schema and access patterns

| Object | Table type | Minimum logical columns/constraints |
| --- | --- | --- |
| `APP.USERS` | Hybrid | `user_id` PK, created/updated UTC timestamps, account status |
| `APP.USER_IDENTITIES` | Hybrid | `(issuer, subject)` PK or unique key, `user_id` FK, created timestamp |
| `APP.USER_PREFERENCES` | Hybrid | `user_id` PK/FK, target JLPT level, optional preferences, updated timestamp |
| `APP.SAVED_ITEMS` | Hybrid | `saved_item_id` PK, `user_id` FK, content fixture/version reference, selected span and saved explanation, created timestamp; owner/list index as justified |
| `CONTENT.CONTENT_FIXTURES` | Standard | stable fixture ID/version, original Japanese text, level, source/license |
| `OPS.SCHEMA_MIGRATIONS` | Standard | version, checksum, applied timestamp, runner metadata/status; serialized runner |
| `AI.AI_EVALUATION_RESULTS` | Standard | run/case/provider/model/prompt version, status, latency, usage, rubric scores |

- [ ] Produce logical ERD and data dictionary with exact Snowflake types, lengths/nullability, UTC convention, PK/FK/unique/index choices and query patterns. Include expected list ordering and pagination.
- [ ] Keep enforced Hybrid Table relationships within supported constraints; do not declare an unsupported FK from Hybrid to standard fixture table. Validate fixture existence in application code. Standard table PK/unique declarations are not a substitute for enforced uniqueness.
- [ ] Define opaque IDs (UUID or equivalent), identity uniqueness, preference level domain validation, and ownership predicates. Define idempotency semantics for save requests and concurrent first-login behavior. If same request key is reused with different payload, reject it; do not silently overwrite.
- [ ] Specify Japanese text and selection offset contract, including UTF-16/code-point conversion and exact passage version. Use original fixture content rather than unofficial copied exam materials.
- **Deliverable:** `docs/design/m0-data-model.md` and ERD; migration plan.
- **Accept:** each endpoint has a query path and clear ownership/constraint behavior; unsupported Snowflake features identified before SQL implementation.

### M0.3-T02 — Implement migrations and bootstrap separation
- [ ] Choose migration runner (small versioned SQL runner or supported existing tooling) and justify choice. Separate administrative bootstrap from migrations executed by migrator role.
- [ ] Create ordered migrations e.g. `V0001__migration_history.sql`, `V0002__app_identity.sql`, `V0003__saved_items_and_fixtures.sql`, `V0004__ai_evaluation.sql`; adapt exact numbering as needed. Make the runner serialize execution, validate checksums, check applied versions and stop on drift/failure.
- [ ] Provide plan/dry-run, apply and status commands. Snowflake DDL may commit independently; document partial-failure recovery and postcondition validation rather than promising transactional DDL rollback.
- [ ] Define privilege grants after objects exist, including access to only necessary tables. Do not edit applied migrations; use new forward migrations.
- [ ] Execute against a dedicated approved DEV database, verify object types and constraints; rerun to confirm no unexpected changes. Test failed migration handling in a disposable authorized context.
- **Deliverable:** SQL files, migration runner/config, exact commands and recovery notes.
- **Accept:** clean initialization/reapply verified on actual Snowflake; checksums/status correct; failure reported without marking incomplete migration successful. Mock runner tests alone do not close this task.

### M0.3-T03 — Synthetic fixtures and persistence checks
- [ ] Create deterministic seeds for two independent synthetic users/preferences, Japanese sample passages and saved explanations (or register users through API later). Keep fake identities distinct from live OIDC identities; never include real user content.
- [ ] Test insert/read/update/delete, PK/unique/FK rejection where enforced, transaction rollback and user-owned filtering; check Unicode round-trip and selected-span validation.
- [ ] Make seeding repeatable or isolate by run ID. Cleanup targeted test records only; do not truncate shared data.
- **Deliverable:** `database/seeds/`, integration tests and evidence.
- **Accept:** synthetic dataset and expected test cases are reproducible; integrity and transaction checks verified live; no cross-user data in owner-filtered reads.

**Phase gate:** schema and migrations reproducible, identity and ownership invariants defined and checked, two-user synthetic fixtures ready.

## 7. M0.4 — Backend foundation

**Goal:** FastAPI service with validated contracts and interchangeable mock/live persistence without direct database access from client.

### M0.4-T01 — API skeleton, configuration and health
- [ ] Establish `apps/api/` with typed config, domain/service/repository modules and tests. Keep shared worker code importable through proper package layout; no worker deployment yet.
- [ ] Define explicit local/mock, test and live DEV modes. Configuration fails closed on missing live secrets; forbid mock auth in deployed modes. Use environment variables/safe secret references, not checked-in values.
- [ ] Add `GET /health/live` (process only) and `GET /health/ready` (bounded dependency status; no secret details, return 503 if required dependencies unavailable). Avoid frequent warehouse wakeups from readiness probes; measure cost-aware strategy and document it.
- [ ] Implement consistent errors, request/correlation IDs, structured redacted logs, request size/time limits and explicit CORS origins.
- **Deliverable:** runnable service and config reference, health/error tests.
- **Accept:** mock service runs without credentials, readiness indicates correct status, invalid live config fails, no raw secrets or SQL returned.

### M0.4-T02 — Persistence and service layer
- [ ] Define repository protocols for users, identity mapping, preferences and saved items. Implement in-memory/fake repository for local tests and Snowflake repository with parameterized SQL.
- [ ] Use bounded connection management with per-request checkout, timeouts, rollback/reset/close on failure; do not share sessions concurrently. Use sync handlers or bounded offloading for blocking connector.
- [ ] Implement transaction boundaries for account initialization and writes; resolve race on duplicate identity by enforced unique key and safe retry/refetch. Define saved-item idempotency and stable pagination. Handle timeout/ambiguous commit without blind write retry.
- [ ] Add domain unit tests and opt-in live repository tests covering failures and user ownership. Track connector/query IDs only when safe.
- **Deliverable:** repository interfaces, fake/live implementations, unit and integration tests.
- **Accept:** fake and live implementations satisfy same relevant behavioral contract; no SQL concatenation; safe connection lifecycle and transaction behavior.

### M0.4-T03 — Define versioned API

| Method | Path | Behavior |
| --- | --- | --- |
| GET | `/api/v1/me` | Return authenticated internal profile; ensure registration mapping per approved flow. |
| PATCH | `/api/v1/me/preferences` | Validate and update only current user's preferences. |
| GET | `/api/v1/saved-items` | List current user's items, bounded pagination and stable order. |
| POST | `/api/v1/saved-items` | Validate fixture/version/span/explanation and create owned item; support agreed idempotency. |
| DELETE | `/api/v1/saved-items/{id}` | Delete own item; consistent missing/foreign behavior. |

- [ ] Add Pydantic request/response models, HTTP semantics (401 unauthenticated, 403 missing API scope, 404 missing/foreign private item, 422 malformed inputs or consistent documented alternative), input limits and OpenAPI export.
- [ ] Use dependency-injected synthetic principal in explicit test mode only until real OIDC is implemented in M0.5. Never enable an arbitrary user-ID header in deployed mode.
- [ ] Add endpoint tests for happy/error paths, repeated saves, pagination, invalid JLPT level, invalid Unicode span and foreign IDs. Ensure no user-supplied owner field controls identity.
- **Deliverable:** OpenAPI contract and API tests; documented sample requests with dummy values.
- **Accept:** all endpoints callable in local test mode; validated behavior and ownership tests pass. Live persistence/real login verified in subsequent gates.

**Phase gate:** reproducible API, fake/live repository contract, health and versioned endpoints; no unprotected remote deployment.

## 8. M0.5 — Authentication and authorization

**Goal:** two independent identities can authenticate and use only their own data.

### M0.5-T01 — Select/configure identity provider
- [ ] Compare Entra External ID and at least one practical compatible OIDC alternative using cost, Expo web/native support, developer experience and data policy. Confirm provider availability and owner approval; document ADR-0003.
- [ ] Register DEV API audience/scope and appropriate public client(s); set exact redirect/logout URIs for web and later native testing. Use Authorization Code + PKCE and provider-supported libraries. Do not embed a client secret in Expo.
- [ ] Document token lifecycle, issuer/JWKS discovery, expected audience/scope, key rotation, logout and safe client storage. Prefer established SDK handling; consider browser security and XSS/CSRF where relevant.
- **Deliverable:** provider setup runbook and ADR, redacted non-secret config example.
- **Accept:** approved dev provider and configured application/API; usable discovery metadata and test identity; no passwords implemented locally.

### M0.5-T02 — Validate API access and map identities
- [ ] Verify token signature against trusted issuer JWKS, allowed algorithm, issuer, audience, expiry/not-before and required scope/role. Distinguish access tokens from ID tokens; never trust client-supplied identity.
- [ ] Map `(issuer, subject)` to stable internal `user_id`; implement transactional first sign-in including default preferences and race handling. Do not key users by email.
- [ ] Require current principal in all private services/repositories. Protect owner-scoped queries, cache keys and future worker jobs. Use a consistent 404 for foreign/missing item IDs where appropriate.
- [ ] Ensure real deployment cannot start with mock mode or debug identity bypass. Add secure logging/redaction.
- **Deliverable:** auth dependency/middleware, identity service and tests.
- **Accept:** valid access token accepted, invalid/missing/expired/wrong issuer/audience/scope/signature denied, duplicate first login resolves to one user.

### M0.5-T03 — Verify two-user isolation
- [ ] Register two synthetic test accounts A and B with real provider, using approved dev environment. Create distinct preferences/items via authenticated API.
- [ ] Test B listing while A owns items; B attempts read/delete by A's ID; spoofed owner field; invalid/expired token; concurrent first-login; logout/token handling and wrong audience. Verify A data unchanged after denied operations. Apply equivalent unit/negative tests in CI.
- [ ] Check service credentials are absent from client, API responses and logs. Document account deletion/retention design gaps for later release (not required to implement public lifecycle UI here).
- **Deliverable:** isolation test report, sanitized token-validation evidence and security checklist.
- **Accept:** zero observed cross-user access; both real test users register/sign in and persist separate records; no bypass in deployed mode. Mock-only testing is not enough for real-auth gate.

**Phase gate:** real OIDC integration and ownership tests pass, no known unresolved critical auth defect.

## 9. M0.6 — Frontend foundation

**Goal:** usable web-first prototype with navigation and authenticated vertical slice; no live AI or full learner engine.

### M0.6-T01 — Expo shell and navigation
- [ ] Scaffold Expo/React Native TypeScript client compatible with selected SDK. Configure web target, navigation, layout and strict TS checks. Pin dependencies and commit lockfile.
- [ ] Implement loading/error/empty states, login, profile/preferences, fixture reader and saved-items screens. Accessible labels, keyboard focus, responsive layout and Japanese font rendering.
- [ ] Use generated OpenAPI client or small typed API wrapper; decide and document. Set public base URL via safe config, never add private keys/provider credentials.
- **Deliverable:** client shell and build/run scripts.
- **Accept:** web build and local smoke test work; basic navigation and UI states covered. Do not claim native compatibility without tests.

### M0.6-T02 — Auth flow and profile
- [ ] Integrate selected provider SDK for web Authorization Code + PKCE, correct redirect flow and API access token. Handle expired sessions, sign-out and clear account-specific cache on switch.
- [ ] Load `/api/v1/me`, display profile and edit target JLPT level via PATCH. Handle validation errors and network failure without misleading success.
- [ ] Test login redirect, sign-in, reload, logout and two users on same device/browser with appropriate account separation.
- **Deliverable:** authenticated client flow and integration tests.
- **Accept:** real DEV login and preferences persistence work; account switching clears previous user's visible state.

### M0.6-T03 — Fixture reading and saved items
- [ ] Render an original Japanese fixture with explicit fixture label. Offer selectable text or deterministic preset spans if native/web selection parity is deferred. Save a hardcoded explanation via API, not a live tutor call.
- [ ] Implement listing, creation and deletion with loading/empty/error states and repeated-submit protection. Persist saved items after reload/relogin. Use server-authorized fixture/version and validate ranges.
- [ ] Verify Japanese text display and code-point selection contract for repeated words and supplementary characters. Ensure no user state is exposed after logout.
- **Deliverable:** working end-to-end minimal reading/saved-items UI and smoke tests.
- **Accept:** A logs in, saves a fixture explanation, changes preferences, reloads, deletes own item; B cannot see A's records. Fixture clearly distinguished from AI-generated result.

**Phase gate:** authenticated web-first vertical slice passes with actual DEV persistence. Native emulator/app-store work deferred.

## 10. M0.7 — Snowflake feasibility and performance benchmarks

**Goal:** determine whether the preferred operational store satisfies correctness, responsiveness and cost expectations. Do not infer viability from one successful query.

### M0.7-T01 — Define and implement benchmark harness
- [ ] Create `tests/performance/` runner with seeded synthetic data and configurable user counts, request rate, duration, warm-up, random seed and timeouts. Default to a dry run or local mock; live requires explicit DEV flag and owner-approved limits.
- [ ] Define realistic dataset sizes, query mix (point lookup, preference write, save, list/delete), target RPS/think time, request count, load pattern and maximum in-flight requests. Separate database-only and API end-to-end timings; identify cold and warm runs.
- [ ] Record region, client location, warehouse settings, driver version, pool size, schema/indexes, dataset size, query IDs/tags where useful, concurrency, sample count and execution window. Capture p50/p95/p99, throughput, failures, throttling, retries and cost usage sources.
- [ ] Cap test duration, workload concurrency and spend; implement stop condition for repeated failures or limits. Do not run unbounded 100-user load without approval.
- **Deliverable:** executable harness, configuration and result template.
- **Accept:** deterministic dry-run/mock and bounded live plan reviewed; raw evidence sanitized; success/error denominators defined.

### M0.7-T02 — Measure warm/cold and concurrent workloads

Proposed targets (subject to owner approval and evidence; not vendor guarantees):

| Metric | Initial target |
| --- | --- |
| Warm DB point lookup p95 | <= 150 ms |
| Warm DB write p95 | <= 200 ms |
| Warm non-AI API p95 | <= 500 ms |
| Initial concurrent active users | 10 |
| Expanded active-user test | 50 then 100 if approved and safe |
| Unexpected failure rate | < 0.1% (record sample counts/uncertainty) |
| Cross-user leakage | 0 observed |
| Lost/duplicated logical updates | 0 observed |

- [ ] Run single-user baseline, then 10 concurrent simulated users; only expand if initial run stable and cost approved. Specify active vs simultaneous requests. Use sufficient repeated samples; do not claim statistical reliability from tiny runs.
- [ ] Measure primary-key lookup, indexed owner listing, inserts, updates, mixed read/write and connection checkout. Measure cold resume separately from warm queries and record suspend behavior.
- [ ] Compare at least two reasonable pool configurations and auto-suspend settings if budget allows. Confirm latency and cost implications; avoid overprovisioning by default.
- [ ] Report unsuccessful runs as evidence; investigate throttling/timeouts and do not cherry-pick.
- **Deliverable:** sanitized raw metrics and benchmark summary.
- **Accept:** baseline and 10-user results measured on live Snowflake; expanded run measured or approved deferral documented; targets compared transparently.

### M0.7-T03 — Validate correctness and consistency
- [ ] Test transaction commit/rollback, duplicate identity registration, concurrent preference/save writes, owner filtering and idempotency on ambiguous timeout/retry. Define expected final state before run and reconcile actual state after.
- [ ] Test read-after-write in same session and different pooled sessions. Review current Snowflake Hybrid Table consistency settings and cross-session guarantees; choose an explicit strategy (e.g. supported read-latest-writes setting if appropriate) and measure latency impact. Do not hide stale reads with arbitrary sleeps.
- [ ] Test constraints, indexes, lock contention, concurrent independent users, service role permissions and operational failure recovery. Check no lost logical updates under defined semantics (e.g. last-write-wins if explicitly intended for preferences).
- **Deliverable:** correctness matrix and reconciliation results.
- **Accept:** observed integrity, ownership and transaction results satisfy defined semantics; no unexplained duplicates/loss or leakage.

### M0.7-T04 — Analyze cost and make storage decision
- [ ] Use Snowflake warehouse metering/query history, storage and applicable AI/serverless usage views; account for reporting lag and minimum resume charges where applicable. Verify current pricing and contract; distinguish measured usage/credits from estimated currency. Resource monitors do not enforce every cost category.
- [ ] Estimate pilot and small SaaS usage scenarios from measured workload and idle/resume behavior. Clearly state assumptions, currency, query frequency, active hours, pricing source and uncertainty. Compare cost vs responsiveness under alternative auto-suspend policies.
- [ ] Record ADR-0004 with results, limitations, options: proceed with Hybrid Tables; proceed with mitigations/retest; defer decision if evidence insufficient; or request approval for an alternative operational store with Snowflake retained for content/analytics.
- [ ] Identify unacceptable latency/cost/correctness results, corrective action and retest criteria. Do not automatically change storage architecture.
- **Deliverable:** `evidence/M0.7-snowflake-feasibility.md`, metrics files and ADR-0004.
- **Accept:** owner reviews and approves decision; no critical correctness/isolation failures accepted silently; any target exceptions documented with mitigation and retest plan.

**Phase gate:** empirical evidence and accepted storage ADR. If live Hybrid Tables are unavailable, mark this phase BLOCKED, not passed.

## 11. M0.8 — AI provider evaluation

**Goal:** evaluate Japanese-language quality, structured-output reliability, latency and unit cost without implementing full production generation/tutor workflows.

### M0.8-T01 — Provider contract and deterministic tests
- [ ] Define typed provider interface for generation requests/responses, model/config, structured output, streaming capability, timeout/error categories and usage. Do not imply every provider supports identical features; use explicit capability flags and a deterministic fake.
- [ ] Implement OpenAI API and Snowflake Cortex adapters only for needed features; verify current supported SDK/functions, model access and region. Use safe prompt and schema versions, bounded retry/backoff, request-size limits and cancellation where supported.
- [ ] Keep all calls server-side. Never log keys/full private prompts; use synthetic cases. Check provider data-retention and cross-region policy before real learner data is ever transmitted.
- **Deliverable:** provider interface, fake, adapters, schema validation and tests.
- **Accept:** deterministic fake tests pass; malformed output, timeout, rate limit, unsupported capability and usage paths handled without fake success.

### M0.8-T02 — Build Japanese evaluation corpus
- [ ] Create 30–50 original representative cases, emphasizing N2/N1 reading/kanji with some lower-level cases. Use stable case ID, input/context, expected output schema, expected answer/acceptable alternatives, rubric and tags. Preserve JSON UTF-8 and prompt version.
- [ ] Cover passage generation; natural sentence construction; context-sensitive kanji readings (e.g. 生物 vs 生ビール); similar vocabulary/grammar; highlighted phrase explanations; comprehension questions with one defensible answer; structured JSON; ambiguity/uncertainty; malicious instructions embedded in passage content; Unicode and boundaries.
- [ ] Create human review rubric (0–4 per accuracy, naturalness, difficulty fit, context grounding and pedagogical usefulness). Separately record strict schema validity, answer ambiguity, hallucination/unsupported claims and instruction-injection failure. Define critical failure rules and expected outputs before seeing provider responses.
- [ ] Avoid official exam reproduction or unsupported official difficulty claims. Record original source/license for every case; human review by qualified Japanese speaker/learner where possible, and distinguish automated checks from human judgments.
- **Deliverable:** `tests/ai_evaluation/cases.jsonl`, schemas, rubric and prompt templates.
- **Accept:** 30–50 documented cases cover categories, validation is repeatable, and expected outcomes/rubric are reviewed.

### M0.8-T03 — Run bounded evaluation and compare
- [ ] Obtain owner approval for provider/model IDs, spend cap, test corpus and number of calls. Verify credentials, Cortex grants, region/cross-region behavior and account limits. Use same cases and comparable parameters; record provider-specific differences rather than forcing false equivalence.
- [ ] Execute calls under per-run request/token/timeout ceiling. Record model/version, settings, prompt version, timestamp, schema status, error category, latency, token/usage information, estimated cost and human scores. Track missing usage as unknown, not zero.
- [ ] Compare quality, latency p50/p95, valid-output rate, critical failure count and cost per case/task; report sample count and subjective evaluation limitations. Do not choose by cost alone or treat model confidence as correctness.
- [ ] Decide candidate routing for simple definitions vs complex passages, fallback rules, retry constraints and uncertainty display. Propose quality thresholds and human review for later milestones; no production provider activation yet.
- **Deliverable:** evaluation runner, sanitized results, report `evidence/M0.8-ai-evaluation.md` and ADR-0005.
- **Accept:** fake tests and approved real comparisons run; score/cost evidence and limitations recorded; owner approves provider strategy or records blocker/retest. Unavailable provider explicitly marked, not invented.

**Phase gate:** AI evaluation evidence and approved provider direction. No live user data or uncontrolled inference.

## 12. M0.9 — Cloud deployment and milestone review

**Goal:** deploy approved development vertical slice with minimal operations and cost safeguards; reconcile implementation with design.

### M0.9-T01 — Infrastructure plan and deployment artifacts
- [ ] Verify authorized Azure subscription, supported region, resource group, quotas and current service pricing. Document resource names, SKU/scale limits, expected cost, tags, ownership and teardown. Choose IaC (Bicep proposed) and ADR-0006.
- [ ] Prepare API Dockerfile (non-root where practical, pinned base, minimal runtime, no secrets in layers), `.dockerignore`, client web build/hosting strategy and IaC under `infrastructure/azure/`. Local container smoke test first.
- [ ] Plan Container Apps, required registry, Key Vault, logs/metrics and appropriate network/ingress. Separate API identity from Azure deployment identity; use managed identity for supported Azure access and approved Snowflake auth. Service Bus and worker: define interface/optional IaC only, provision only if a concrete M0 test requires them. No production queue dependency for CRUD.
- [ ] Configure bounded replica range, timeouts, allowed origins, HTTPS, readiness/liveness, alerting and resource cleanup. Understand scale-to-zero/cold-start implications. Consider static web hosting or separate client container; document selected path and cost.
- [ ] Run local build and IaC validation/what-if when supported and approved. Do not create resources without deployment approval.
- **Deliverable:** deployment artifacts, infrastructure plan, redacted config and runbook.
- **Accept:** local containers/build work; deployment plan reviewed including cost, access and teardown; owner approves scope before provisioning.

### M0.9-T02 — Deploy and verify DEV vertical slice
- [ ] Provision only approved resources; confirm target subscription/group. Configure secrets via secure references, DEV Snowflake role, OIDC issuer/audience and explicit live mode. Restrict access to invited pilot/test users; no open signup or unrestricted public data access.
- [ ] Deploy API and web client; configure approved redirect URIs, TLS and CORS. Run health/readiness, real login, preferences, fixture save/list/delete, cross-user denial and invalid token smoke tests from deployed environment.
- [ ] Check logs/metrics (request latency, error rate, database connectivity), query usage and budget alerts; ensure credentials and private content absent. Record deployed revisions, environment, access restrictions, rollback and cleanup steps.
- [ ] Test rollback procedure or document dry-run where actual rollback is not authorized. Stop/suspend unused resources per agreed policy; review ongoing cost.
- **Deliverable:** deployment evidence, sanitized configuration and runbook, smoke test report.
- **Accept:** authorized DEV application reachable by intended testers, real OIDC and Snowflake persist data, negative access tests pass, cost controls and rollback/cleanup documented. No deployment claim without real verification.

### M0.9-T03 — Close milestone and prepare next
- [ ] Review every task and exit criterion in §13; record status/evidence or specific blocker. Reconcile root README, SDD (if present), actual code and ADRs. Resolve or explicitly approve outstanding architecture changes.
- [ ] Summarize test results, measured Snowflake/AI findings, actual spend where available, remaining risks and known defects. Confirm no secrets or unintended real resources. Verify clean-checkout docs and CI state.
- [ ] Propose M1 scope and prerequisites using approved decisions, especially storage, lexical data licensing and content model. Do not start M1 automatically.
- **Deliverable:** `evidence/M0.9-milestone-review.md`, final task matrix, accepted ADRs and next milestone proposal.
- **Accept:** owner reviews exit gate, accepts or explicitly defers blockers; milestone status reflects evidence.

## 13. Milestone definition of done

Use this checklist only after individual task acceptance checks. Each item requires evidence path or approved exception. A failed security/correctness invariant is a release blocker; do not waive it merely to finish the milestone.

- [x] DOD-01 Clean checkout can initialize local environment with documented commands and locked dependencies. (M0.1)
- [ ] DOD-02 Snowflake infrastructure and schema can be recreated through reviewed scripts; migration history and service privileges verified. (M0.2–0.3)
- [ ] DOD-03 API communicates with real DEV Snowflake via least-privilege identity and safe connection/transaction handling. (M0.4)
- [ ] DOD-04 Two real test users can register and log in through approved OIDC. (M0.5)
- [ ] DOD-05 Authenticated users can update preferences and save/retrieve/delete private fixture items through web client. (M0.6)
- [ ] DOD-06 Negative access and token-validation tests demonstrate isolation; no known critical auth/correctness defects. (M0.5–0.7)
- [ ] DOD-07 Snowflake warm/cold, concurrency, consistency, integrity and cost evidence collected; limitations documented. (M0.7)
- [ ] DOD-08 Storage ADR reviewed and accepted; unresolved feasibility explicitly blocks architecture-dependent work. (M0.7)
- [ ] DOD-09 Japanese AI test corpus, provider evaluations, usage and quality report completed or explicitly approved restricted scope; provider ADR accepted. (M0.8)
- [ ] DOD-10 Approved DEV cloud deployment and real vertical-slice smoke tests verified; logs, budget, rollback and cleanup documented. (M0.9)
- [ ] DOD-11 Automated tests pass or exact not-run reasons recorded and accepted; design docs, ADRs, task statuses and evidence updated. (M0.9)

### Out of scope for M0

Full lexical/kanji ingestion, production generated passages, real contextual tutor UI, mastery algorithms, spaced repetition, billing, production HA, vector database, Kubernetes and app store publishing. Do not add them to this milestone without explicit scope change.

## 14. Evidence and status tracking

Maintain individual task status as work progresses. Update this index and phase summary when work is verified. Use relative evidence paths and exclude secrets, unredacted tokens, real account content and private keys.

| Task | Status | Evidence / blocker |
| --- | --- | --- |
| M0.1-T01 | DONE | [Local environment verified](evidence/M0.1-environment.md). Docker engine unavailable. |
| M0.1-T02 | DONE | [Workspace and isolated checks](evidence/M0.1-T02-monorepo.md) |
| M0.1-T03 | DONE | [Workflow and clean verification](evidence/M0.1-T03-automation.md) |
| M0.2-T01 | BLOCKED | [Stage A verified](evidence/M0.2-snowflake.md). Edition and rates pending. |
| M0.2-T02 | BLOCKED | [Bootstrap prepared](evidence/M0.2-snowflake.md). No Stage B approval or live reapply. |
| M0.2-T03 | BLOCKED | [Role matrix and smoke plan](evidence/M0.2-snowflake.md). No grants or service identity authorized. |
| M0.3-T01 | NOT_STARTED | — |
| M0.3-T02 | NOT_STARTED | — |
| M0.3-T03 | NOT_STARTED | — |
| M0.4-T01 | NOT_STARTED | — |
| M0.4-T02 | NOT_STARTED | — |
| M0.4-T03 | NOT_STARTED | — |
| M0.5-T01 | NOT_STARTED | — |
| M0.5-T02 | NOT_STARTED | — |
| M0.5-T03 | NOT_STARTED | — |
| M0.6-T01 | NOT_STARTED | — |
| M0.6-T02 | NOT_STARTED | — |
| M0.6-T03 | NOT_STARTED | — |
| M0.7-T01 | NOT_STARTED | — |
| M0.7-T02 | NOT_STARTED | — |
| M0.7-T03 | NOT_STARTED | — |
| M0.7-T04 | NOT_STARTED | — |
| M0.8-T01 | NOT_STARTED | — |
| M0.8-T02 | NOT_STARTED | — |
| M0.8-T03 | NOT_STARTED | — |
| M0.9-T01 | NOT_STARTED | — |
| M0.9-T02 | NOT_STARTED | — |
| M0.9-T03 | NOT_STARTED | — |

Suggested evidence record (`evidence/<task-id>-<topic>.md`):

```markdown
# <Task ID> — <title>
- Date / commit:
- Environment: local/mock | live DEV
- Status: DONE | IN_PROGRESS | BLOCKED | NOT_STARTED
- Deliverables / paths:
- Commands and results (pass/fail/skip/not-run):
- Acceptance criteria and evidence:
- Decisions / ADR references:
- Cost incurred or unknown (live only):
- Remaining risks / blockers / owner action:
- Next eligible task:
```

For live runs record exact test configuration, timestamps, sample sizes, expected outcomes, real outcomes and relevant sanitized query/run IDs. For a failed or partial test preserve evidence and corrective plan. An agent must not populate this table with imaginary results or automatically mark every checklist item complete after code generation.

## 15. Reference documentation

Verify vendor requirements at implementation time; these are starting references, not guarantees for a particular account.

- [Snowflake Hybrid Table limitations](https://docs.snowflake.com/en/user-guide/tables-hybrid-limitations) — trial restriction, constraints, consistency, quotas and supported features.
- [Create Hybrid Tables](https://docs.snowflake.com/en/user-guide/tables-hybrid-create) and [best practices](https://docs.snowflake.com/en/user-guide/tables-hybrid-best-practices).
- [Snowflake key-pair authentication](https://docs.snowflake.com/en/user-guide/key-pair-auth) and [resource monitors](https://docs.snowflake.com/en/user-guide/resource-monitors).
- [Snowflake Python connector](https://docs.snowflake.com/en/developer-guide/python-connector/python-connector).
- [Microsoft Entra External ID architecture](https://learn.microsoft.com/en-us/entra/architecture/deployment-external-authentication-access-control) and [OAuth authorization code + PKCE](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-auth-code-flow).
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/overview), [Azure Key Vault](https://learn.microsoft.com/en-us/azure/key-vault/general/overview).
- [Expo](https://docs.expo.dev/), [FastAPI](https://fastapi.tiangolo.com/), [uv](https://docs.astral.sh/uv/), [pnpm](https://pnpm.io/).
- [OpenAI API](https://platform.openai.com/docs/) and [Snowflake Cortex AI](https://docs.snowflake.com/en/user-guide/snowflake-cortex/overview).

**Next gate: M0.2-T01.** Confirm commercial terms and review the [Stage B proposal](snowflake-dev-proposal.md) before authorizing any provisioning.
