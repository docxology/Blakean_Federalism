# Contributing to Blakean_Federalism

This repository owns the *States Change* argument, political vocabulary, institutional models, authored readings, and manuscript. Shared corpus custody and generic methods belong in the public [Blake repository](https://github.com/docxology/blake).

## Workflow

1. Read [AGENTS.md](AGENTS.md), [docs/repository-standard.md](docs/repository-standard.md), and the relevant contract in [docs/README.md](docs/README.md).
2. Create a focused branch from `main` in an isolated Git worktree; keep the canonical checkout untouched.
3. Keep code, docs, manuscript, tests, and [CHANGELOG.md](CHANGELOG.md) in sync. Preserve released PDF bytes, tags, DOIs, historical receipts, and provider corpus boundaries.
4. Run the checks in [docs/verification.md](docs/verification.md): source-only tests, lint, format, type checks, version consistency, and manuscript validation.
5. Open a pull request describing the problem, change, and validation evidence. Required CI checks must pass; never force-push, move tags, or bypass failing gates.

## Manuscript and research changes

Never hand-edit generated or rendered outputs or rewrite an old qualification receipt. Edit the authored token-driven sources under `docs/manuscript/` only with the pinned native workflow and a fresh output epoch; the standard offline sections listed in `docs/manuscript/config.yaml` are placeholder-free summaries documented in [docs/manuscript/README.md](docs/manuscript/README.md). Do not include secrets, provider corpus files, or machine-local absolute paths in tracked files.
