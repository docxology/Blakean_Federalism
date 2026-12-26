# Getting started

*States Change: Blakean Federalism and composition without capture* is Daniel Ari Friedman's source-bound working paper and research application on poetic states, temporal nations, plural persons, and accountable shared rule.

## Prerequisites

- Python 3.11 or later (the published qualification records Python 3.15.1 host and a separate Python 3.14 template environment for native production)
- [uv](https://docs.astral.sh/uv/) for the locked environment
- PyYAML for the repository-standard manuscript helper scripts

## Install and inspect the CLI

```bash
uv sync --locked --no-editable --extra manuscript
uv run --locked --no-sync blakean --help
```

The `blakean` CLI exposes the research commands (`import-corpus`, `analyze`, `search-corpus`, `build-search-workspace`, `corpus-statistics`, `timing-atlas`, `render-manuscript`, and others). See the [operating guide](../operating-guide.md) and [API interfaces](../api/README.md) for inputs, outputs, and custody destinations.

## Run the bounded source-only check

A public clone without the retained corpus can run:

```bash
uv run --locked --no-sync pytest -c pyproject.toml tests/test_publication_source_closure.py -q
```

The full research suite requires the authorized retained fixtures described in [PRIVACY.md](../../PRIVACY.md). Inspect [../verification.md](../verification.md) for what each check proves and [../repository-standard.md](../repository-standard.md) for the repository contract. Use [../documentation-index.md](../documentation-index.md) for the complete documentation map.
