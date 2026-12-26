# ADR-0001 — Monorepo and local tooling

**Proposed** · 2026-12-19 · M0.1-T02 · Supersedes none

## Context

The first checks must run without credentials. Windows developers and Linux CI need the same resolved dependency graphs. A future worker must be able to import application code without manipulating Python's search path.

## Decision

- Use one uv 0.14.0 workspace and root `uv.lock`. Python 3.12.16 is the reference interpreter. The root owns development tools. `apps/api` builds an installable `jlpt_api` package using the `src` layout. When a worker is needed, add a workspace member with an explicit workspace dependency to share domain code. Keep HTTP startup out of package imports.
- Use a private pnpm 11.25.0 workspace, Node 24.12.0 and one root `pnpm-lock.yaml`. Corepack reads the root pin. Expo SDK 58 supplies the React Native and React compatibility set. Keep TypeScript strict. Use Expo's ESLint configuration, Prettier and Ruff with UTF-8 and LF. Use ESLint 9 temporarily because the React and import plugins' peer ranges exclude 10. Revisit as the SDK updates.
- Test the HTTP contract in process with FastAPI TestClient. Build the web bundle and run Playwright against the actual export on loopback. This costs a browser installation but catches bundling and rendering failures a component mock would miss.
- Default to local checks without service configuration. Keep credentials outside Git. Never put secrets in client variables. Require review before enabling dependency build scripts.

## Alternatives and consequences

Separate dependency locks per process could let shared code resolve differently. A single lock per ecosystem requires coordinated upgrades but makes drift detectable in CI. An uninstalled source tree with path overrides would risk imports working only from certain directories. The workspace install exercises packaging on every clean setup. No worker, database or identity service is needed for the process and rendering tests.

## Evidence

[Environment](../milestones/evidence/M0.1-environment.md) · [Workspace checks](../milestones/evidence/M0.1-T02-monorepo.md) · [Local commands](../../README.md#setup-and-commands)

Owner acceptance remains open.
