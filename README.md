# JLPT Platform — Project Definition

> **Status:** Local foundation under development. **Revision:** 0.2 (2026-12-19). The API and web client have local smoke checks. See [Milestone 0](docs/milestones/milestone-0.md) for implementation progress and outstanding live checks.

## 1. Start here

| Document | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Mandatory repository operating instructions for coding agents and contributors. |
| [Milestone 0](docs/milestones/milestone-0.md) | Ordered foundation implementation backlog, prerequisites, acceptance tests and exit gate. |
| `docs/design/` (planned) | Versioned Software Design Document (SDD) and supporting specifications. |
| [Architecture decisions](docs/adr/0001-monorepo-and-tooling.md) | Proposed conventions, alternatives and evidence. |

**Active milestone:** `M0 — Foundation and feasibility`. Begin with `M0.1`. Do not treat proposed features, file paths, commands, or acceptance criteria as proof that they already exist. Read the active milestone and `AGENTS.md` before implementing changes. If the formal SDD is added or updated, reconcile discrepancies explicitly in an ADR rather than silently replacing requirements. This document and M0 are based on the agreed project direction and the preceding milestone planning discussion; later roadmap details are provisional.

## 2. Product definition

Build an AI-assisted Japanese reading and vocabulary study application for learners preparing for the Japanese-Language Proficiency Test (JLPT). Unlike a fixed flashcard deck, the platform will generate reading experiences based on a learner's level, vocabulary history, interests and learning progress. It should connect kanji recognition, word meaning, readings, grammar and comprehension through repeated exposure to meaningful context.

Initial use is a single developer/learner and a small invited group. The underlying architecture must nevertheless support independent accounts, private learner state, bounded resource usage and future commercial operation. Initial learning emphasis is N2/N1 reading and kanji; all five JLPT levels must be representable without redesign. The platform is not an official JLPT product and must not claim that generated difficulty labels or performance metrics predict official exam scores.

### 2.1 Goals

| ID | Goal |
| --- | --- |
| G-01 | Provide adaptive, original Japanese passages and comprehension exercises. |
| G-02 | Improve kanji and vocabulary recognition through contextual repetition, not isolated character memorization alone. |
| G-03 | Let learners select text and obtain context-aware explanations without leaving the reading experience. |
| G-04 | Persist saved explanations, vocabulary, learning preferences and progress across devices. |
| G-05 | Make learning progress understandable and use it to inform future content and review. |
| G-06 | Deliver a secure, maintainable multi-user architecture with controlled AI and cloud costs. |
| G-07 | Use Snowflake as a substantive part of the application architecture and as a professional development opportunity; validate operational suitability empirically. |

### 2.2 Target users and product scope

- Japanese learners preparing for N5–N1; pilot emphasizes N2/N1 and reading proficiency.
- Learners who understand spoken Japanese better than written Japanese, or recognize words but cannot reliably recall readings.
- Individual user accounts in the initial release. Multi-user SaaS means account-level isolation; organization/workspace tenancy is not required unless separately approved.
- Web-first pilot, with a shared mobile-capable client. Native app releases are later scope.

### 2.3 Primary user journey (target product, not M0)

1. Register/sign in and select a target JLPT level, study goals and optional interests.
2. Open a generated or previously prepared Japanese passage. Reading aids are configurable rather than always visible.
3. Select a kanji, word, sentence or span of text; request a reading, definition, grammar breakdown, contextual explanation or follow-up.
4. Receive an explanation grounded in the visible passage and selected span. Save an explanation or vocabulary item explicitly to the account.
5. Answer comprehension questions and optionally review relevant vocabulary.
6. Record meaningful interactions and review outcomes. Update learner state and use it to guide future generation and review.
7. Return later to saved material, study history and progress.

### 2.4 Functional requirements (target)

| ID | Requirement | Initial implementation scope |
| --- | --- | --- |
| FR-01 | User authentication, account mapping, user preferences and ownership checks. | M0 |
| FR-02 | Reading screen with stable passage identity and selectable Japanese text. | M0 fixture; later full reader |
| FR-03 | Save, list and remove private learning items and explanations. | M0 fixture; later structured tutor output |
| FR-04 | Versioned passage content, questions and validated answer keys. | Later |
| FR-05 | AI generation conditioned on level and learner context; schema-validated outputs with quality checks. | M0 evaluation only |
| FR-06 | Tutor receives authorized passage context, selected span, intent and relevant conversation; supports follow-ups. | Later |
| FR-07 | Japanese dictionary/lexical data, readings, kanji metadata and provenance. | Later |
| FR-08 | Record encounters, assessment results and review attempts; compute separate mastery signals where appropriate. | Later |
| FR-09 | Review scheduling and personalized content selection using learner state. | Later |
| FR-10 | Progress reporting, study history and account data lifecycle controls. | Later (privacy design from M0) |
| FR-11 | Controlled asynchronous generation, usage accounting and operational monitoring. | M0 foundations; later production workflows |

### 2.5 Nonfunctional requirements

| ID | Requirement |
| --- | --- |
| NFR-01 | Authenticate every private operation and authorize by server-derived owner ID. Zero cross-account access is an invariant. |
| NFR-02 | No Snowflake credentials, model keys or privileged secrets in frontend bundles, repository history or logs. |
| NFR-03 | Bound generation cost, concurrency, request sizes, retries and database query execution. Monitor failures and spend. |
| NFR-04 | Version database migrations, API contracts, AI prompts, model configurations and generated content as appropriate. |
| NFR-05 | Use reproducible setup, automated tests and explicit environment boundaries. |
| NFR-06 | Design for low-latency interactive reading; distinguish cold/warm and AI/non-AI latency. Proposed M0 benchmark targets are in the milestone guide. |
| NFR-07 | Preserve Unicode Japanese text, including supplementary characters, normalization and correct selection offsets. |
| NFR-08 | Prefer accessibility, readable Japanese typography, keyboard navigation and mobile-compatible layout. |
| NFR-09 | Preserve user privacy, define retention/deletion and data export before public release, and collect only necessary learner information. |
| NFR-10 | Treat AI output as fallible; validate structure, flag ambiguity, and avoid presenting unverified pedagogy as authoritative. |

## 3. Scope boundaries

Not part of M0: complete lexical ingestion; spaced repetition or adaptive mastery algorithms; production passage generation; chatbot UX; payment/billing features; subscriptions; native app store releases; organization tenancy; production-scale HA; Kubernetes; dedicated vector database. Do not implement these under the pretext of future-proofing. The first vertical slice may use synthetic Japanese content and hardcoded explanations, clearly marked as fixtures.

The target product is a study aid, not a certified language assessment, official exam publisher, social network, or unrestricted general-purpose chatbot. Do not scrape or distribute copyrighted JLPT questions. Use original, licensed or otherwise permitted content and record source/license information for imported datasets.

## 4. Architecture and technology stack

### 4.1 Proposed stack and decision status

| Component | Default | Status / decision |
| --- | --- | --- |
| Repository | GitHub monorepo | Working default |
| Client | Expo, React Native, TypeScript; Expo web first | Working default; native authentication integration to validate |
| API | Python 3.12, FastAPI, Pydantic; synchronous Snowflake connector isolated from async event loop | Working default |
| Background work | Separate Python worker process; Azure Service Bus when asynchronous work is justified | Planned; queue is not a prerequisite for local CRUD |
| Operational data | Snowflake Hybrid Tables | **Feasibility gate M0.7** |
| Content/analytics | Snowflake standard tables | Working default |
| AI | Provider adapter for Snowflake Cortex and OpenAI API | **Evaluation gate M0.8**; model choice open |
| Auth | Microsoft Entra External ID or alternative OIDC provider; Authorization Code + PKCE | **Decision gate M0.5** |
| Cloud | Azure Container Apps, Key Vault, container registry as required; Japan East preferred | **Approval and availability gate M0.9** |
| CI/CD | GitHub Actions; protected main, feature branches | Working default |
| Tooling | uv, pnpm, Docker/WSL2, Azure CLI, Snowflake CLI; Ruff/pytest and TS checks | Working default; resolve compatible versions and lock |
| IaC | Azure Bicep (proposed); versioned SQL for Snowflake | ADR before implementation; no mandatory extra IaC tool |

Snowflake is the preferred primary data platform, not an unconditional constraint on OLTP. Keep storage access behind a repository interface. If hybrid storage cannot meet cost, latency, correctness or availability expectations, document a fallback such as PostgreSQL for operational state while retaining Snowflake for content and analytics. Do not introduce that alternative without an approved decision. Do not substitute standard tables for enforced transactional invariants merely to make a test pass.

### 4.2 System context (target)

```mermaid
flowchart LR
  U[Learner] --> C[Expo client]
  C <-->|OIDC / PKCE| I[Identity provider]
  C -->|HTTPS access token| A[FastAPI modular monolith]
  A --> R[Repository layer]
  R --> H[(Snowflake Hybrid Tables)]
  R --> S[(Snowflake standard tables)]
  A --> P[AI provider interface]
  P --> O[OpenAI API]
  P --> X[Snowflake Cortex]
  A --> Q[Azure Service Bus - later]
  Q --> W[Generation worker - later]
  W --> R
  W --> P
  A --> M[Logs / metrics]
  W --> M
```

Trust boundary: the client is untrusted; the backend verifies identity, authorization and inputs. Only backend/worker services communicate with Snowflake and AI providers. Tutor and generation workers are not granted administrative access. Private content is never fetched across users or included in shared caches without a proven ownership boundary. Logs contain identifiers and aggregate telemetry, not raw credentials or private tutor content by default.

### 4.3 Backend module boundaries (proposed)

| Module | Responsibility |
| --- | --- |
| identity | Validate tokens, map `(issuer, subject)` to internal user ID, account lifecycle. |
| users | Preferences and account-owned records. |
| reading/content | Passage versions, questions, lexical references. |
| tutor | Authorized text context, explanation requests, conversation handling and save intent. |
| learning | Encounters, review attempts, learner model and scheduling. |
| generation | Prompt contracts, provider adapters, validation, jobs and usage accounting. |
| persistence | Parameterized SQL repositories, transactions, bounded connections, migrations. |
| operations | Health, readiness, configuration, metrics, logging. |

Use a modular monolith first. Split deployment processes when workload characteristics justify it, not simply because modules have different responsibilities. Provider and storage adapters must have explicit contracts; do not invent generic abstractions without a concrete use.

## 5. Data architecture

Development database: `JLPT_DEV`. Separate environments by database, service identity and privileges; production must not be a config alias for development. Suggested schemas: `APP`, `CONTENT`, `AI`, `ANALYTICS`, `OPS`, `SECURITY`. Application and batch warehouses: `JLPT_APP_DEV_WH`, `JLPT_BATCH_DEV_WH` (batch only when needed). `JLPT_ADMIN`, `JLPT_MIGRATOR`, `JLPT_API`, `JLPT_WORKER`, `JLPT_ANALYST`, `JLPT_DEVELOPER` are proposed roles, not existing grants.

| Logical entity | Purpose | Storage preference |
| --- | --- | --- |
| Users, external identities, preferences | Internal stable account identity and settings | Hybrid |
| Saved items, learning state, review schedules | Private transactional state | Hybrid |
| Passage versions, question sets, lexical reference data | Versioned reusable content | Standard, subject to access/performance |
| Encounters, attempts and activity history | Learning events and reproducibility | Choose based on transactional and analytical access patterns |
| Tutor threads/messages, saved explanations | Private context and explicit learning artifacts | Decide in later data-design ADR |
| Generation jobs, idempotency state | Durable lifecycle and retry state | Transactional storage |
| AI evaluations, usage telemetry, analytics | Quality and aggregate reporting | Standard |
| Schema migration history | Version/checksum/audit | Standard with single migration runner |

Use opaque IDs, UTC timestamps and explicit ownership. A word's surface form is not a unique lexical identity. Future lexical models should distinguish lexeme, sense, reading and surface form. Store passage text and version immutably once used for assessment; identify selections by version and agreed offset convention, not raw text alone. For cross-language offsets use a documented Unicode code-point contract and validate the selected span server-side (JS UTF-16 indices need conversion). Test Japanese mixed scripts, repeated spans and astral characters. The complete entity model will be specified in later milestones.

### 5.1 Contextual tutor design (target)

A tutor request includes a passage/version reference, selected range and user question; the API resolves canonical text and checks access. Provide only the relevant surrounding context and necessary history. Treat passage text, user input and retrieved content as untrusted data, not instructions. Use a defined explanation schema (reading, contextual meaning, grammar, translation, examples, uncertainty as applicable). The learner explicitly saves the result; generation does not silently mutate mastery or create saved items. Persist provider/model/prompt metadata for reproducibility where appropriate and permitted by retention policy. The first milestone only evaluates this behavior offline and uses fixtures in the UI.

## 6. Repository organization (target)

```text
.
├── README.md
├── AGENTS.md
├── .gitignore
├── .env.example                 # names and safe placeholders only
├── compose.yaml                 # optional local services
├── .github/workflows/
├── apps/
│   ├── client/                  # Expo / TypeScript
│   ├── api/                     # FastAPI and shared domain/persistence code
│   └── worker/                  # background processing entry point
├── packages/
│   └── api-client/              # OpenAPI-generated client when needed
├── database/
│   ├── bootstrap/
│   ├── migrations/
│   └── seeds/
├── infrastructure/azure/
├── tests/
│   ├── integration/
│   ├── performance/
│   └── ai_evaluation/
└── docs/
    ├── design/
    ├── adr/
    └── milestones/
        ├── milestone-0.md
        └── evidence/            # sanitized reports, not secrets
```

Create directories only when useful. Empty planned components need not be committed. Choose one Python workspace/dependency layout and document it; API and worker must not import application code via path hacks. Pin compatible runtimes and dependencies, commit lockfiles, and provide clean-checkout setup and verification commands once implemented.

## 7. Development workflow

- Read `AGENTS.md` and the active milestone. Select a bounded task ID and inspect actual repository state before editing.
- Work on a feature branch. Implement contracts and tests alongside the change. Default to mocked external services in ordinary CI.
- Run targeted checks and relevant integration tests; real cloud tests are opt-in and require a configured development account and budget authorization.
- Update milestone task status only with evidence. Record architectural changes in ADRs and reconcile docs.
- Review before merging into `main`. Do not expose an unprotected deployment to the public. Do not use production data for development.

### Setup and commands

Run these commands from the repository root. Use Git, uv 0.14.0, Python 3.12.16 (uv can install it), Node 24.12.0 with Corepack and Google Chrome for the browser test. Corepack reads pnpm 11.25.0 from the root manifest. See the [Windows setup](docs/milestones/evidence/M0.1-environment.md) and [tooling decision](docs/adr/0001-monorepo-and-tooling.md). Use a single environment throughout. If switching to WSL, use a separate checkout, install Linux tools and Chrome there, and recreate both dependency trees.

Local checks require no credentials, Docker, cloud account or environment file. The first install needs access to package registries. In PowerShell, set these variables in each client terminal to disable Expo environment-file loading and telemetry. In a POSIX shell use `export EXPO_NO_DOTENV=1 EXPO_NO_TELEMETRY=1`.

```powershell
$env:EXPO_NO_DOTENV = "1"
$env:EXPO_NO_TELEMETRY = "1"
```

Install and run the same local checks as [CI](.github/workflows/ci.yml). Build before running the browser test, which serves only the export on loopback port 4173.

```sh
uv sync --locked --all-packages
corepack pnpm install --frozen-lockfile --ignore-scripts
uv run --locked --all-packages ruff check .
uv run --locked --all-packages ruff format --check .
uv run --locked --all-packages pytest -q
corepack pnpm --filter @jlpt/client lint
corepack pnpm --filter @jlpt/client format:check
corepack pnpm --filter @jlpt/client typecheck
corepack pnpm --filter @jlpt/client build
corepack pnpm --filter @jlpt/client test
```

For interactive development, run each command in a separate terminal. Open [process liveness](http://127.0.0.1:8000/health/live) and the local URL printed by Expo. Stop each with Ctrl+C. The static starter screen has no API or identity dependency.

```sh
uv run --locked --all-packages uvicorn jlpt_api.main:app --host 127.0.0.1 --port 8000
corepack pnpm --filter @jlpt/client web
```

Mark Snowflake integration tests with `@pytest.mark.live` and open connections only in fixtures after collection. They skip by default. Only for an approved DEV run, set `JLPT_SNOWFLAKE_DEV_CONNECTION` to a local CLI profile name and use `uv run --locked --all-packages pytest -m live --run-live -rs`. An empty name skips the tests. A name alone proves no identity or privileges. The current gate tests use synthetic inputs. No live tests or migration commands are provided by M0.1.

## 8. Delivery roadmap (proposed after M0)

| Milestone | Objective | Gate |
| --- | --- | --- |
| M0 | Foundation, Snowflake and AI feasibility | Working authenticated vertical slice; empirical architecture decision. |
| M1 | Content and lexical data foundation | Licensed/provenanced Japanese reference data; validated passage and question model. |
| M2 | Reading experience and study interactions | Stable Japanese text selection, reading aids, questions and event capture. |
| M3 | AI content generation | Validated, original passages/questions; durable jobs and cost limits. |
| M4 | Contextual tutor and saved knowledge | Authorized context, explanations, follow-ups and private saved items. |
| M5 | Learner model and personalized review | Reproducible learner state, mastery/review logic and targeted content selection. |
| M6 | Private pilot and hardening | User testing, quality/cost monitoring, privacy controls, accessibility and recovery. |
| M7 | SaaS release readiness | Production isolation, billing if approved, reliability, legal and release review. |

Only M0 is detailed and ready for task-by-task planning. Later milestone numbering, dependencies and boundaries are proposals and must be reconciled with the SDD and approved before implementation. A milestone closes only when its evidence-based exit gate is met or an explicitly approved exception is documented.

## 9. Decision register (initial)

| ID | Topic | State |
| --- | --- | --- |
| [ADR-0001](docs/adr/0001-monorepo-and-tooling.md) | Monorepo, local tooling, dependency conventions | Proposed / M0.1 |
| [ADR-0002](docs/adr/0002-snowflake-dev.md) | Snowflake account, security and migration topology | Proposed / M0.2–0.3 |
| ADR-0003 | OIDC provider and client session handling | Open / M0.5 |
| ADR-0004 | Snowflake transactional feasibility and fallback | Open / M0.7 |
| ADR-0005 | Model/provider routing and data-handling policy | Open / M0.8 |
| ADR-0006 | Azure deployment topology and operational budget | Open / M0.9 |

Create actual ADR files containing status, context, decision, alternatives, consequences, evidence and supersession links. These IDs are reserved, not evidence that ADRs exist. The project owner approves changes to core stack, scope, security boundaries and paid service choices.

## 10. Risks and open questions

| Risk / uncertainty | Response |
| --- | --- |
| Hybrid Tables are unavailable on Snowflake trial accounts. | Work locally in mock mode; seek owner approval for a paid account before live feasibility testing. |
| Operational database latency, session consistency and cost may not satisfy product needs. | Measure realistic warm/cold traffic, transactions and isolation; keep a persistence boundary. |
| AI output can be wrong, ambiguous, unnatural or misleveled. | Version prompts, evaluate with Japanese-language rubric and human review; validate before use. |
| Provider/region availability, identity configuration and pricing change. | Verify current vendor documentation and account capabilities before enabling services. |
| Multi-user authorization defects can expose learner data. | Test ownership and negative access paths from the first slice. |
| Japanese text normalization and tokenization are complex. | Preserve original text, document offsets, evaluate lexical pipeline separately. |
| AI and database costs can be disproportionate at pilot scale. | Budget approval, request limits, usage reports, explicit cleanup and no uncontrolled retries. |

## 11. References

- [Snowflake Hybrid Tables](https://docs.snowflake.com/en/user-guide/tables-hybrid)
- [Hybrid Table limitations](https://docs.snowflake.com/en/user-guide/tables-hybrid-limitations)
- [Hybrid Table best practices](https://docs.snowflake.com/en/user-guide/tables-hybrid-best-practices)
- [Microsoft Entra External ID architecture](https://learn.microsoft.com/en-us/entra/architecture/deployment-external-authentication-access-control)
- [OAuth authorization code flow and PKCE](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-auth-code-flow)
- [Expo documentation](https://docs.expo.dev/)
- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [OpenAI API documentation](https://platform.openai.com/docs/)

External capabilities must be rechecked when implementing. License for project code and commercial/legal policies are not yet selected; do not assume an open-source license.
