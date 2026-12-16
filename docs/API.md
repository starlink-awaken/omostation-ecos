---
type: ssot
last_updated: 2026-09-04
last-reviewed: 2026-08-26
owner: governance-team
---

# ecos API / Usage Reference

> Quick reference for using **ecos** programmatically and from the command line.

## Command Line

- `uv run python -m ecos` — ecos CLI
- `src/ecos/ssot/tools/mof-schema-validate.py` — MOF schema validate

## Programmatic API

Import `ecos.ssot.tools` for MOF model operations.

## Configuration

- Stack: python
- Dependencies: see [`../pyproject.toml`](../pyproject.toml) (Python) or [`../package.json`](../pyproject.toml) (TypeScript).
- Environment variables and ports: see workspace `protocols/port-registry.yaml` and root `.env.example`.

## Tests

See [`../README.md`](../README.md) for the test command.
