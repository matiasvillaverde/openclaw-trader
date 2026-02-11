# Contributing

## Scope

Contributions should focus on:

- skills (`skills/*`)
- tools (`tools/*`)
- setup/docs (`scripts/*`, `docs/*`)

## Rules

- no secrets in commits
- prefer env vars over hardcoded paths
- include clear failure messages for missing config
- keep outputs machine-readable (JSON) where possible

## Quick checks

```bash
bash -n scripts/*.sh tools/**/*.sh
python3 -m py_compile tools/**/*.py
```
