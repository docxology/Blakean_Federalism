# Blakean Federalism

Daniel Ari Friedman’s *States Change* studies composition without capture through William Blake’s poetic states, persons, plural nations, and accountable shared rule. This repository contains the authored manuscript, domain models, and recorded study inputs and findings.

- [Documentation](docs/README.md) covers setup, verification, research dossiers, and manuscript production.
- [Authored manuscript](docs/manuscript/states-change.md) and [notation](docs/manuscript/notation.md) preserve the argument and source attributions.
- [Published working-paper PDF](Blakean_Federalism.pdf) and [publication record](publication.json) identify the approved 1.0.0 edition. [Zenodo](https://doi.org/10.5281/zenodo.23900617) · [Build the full reader edition](docs/manuscript/README.md#reader-build-from-the-public-deposit)
- [Public reproduction](docs/public-reproduction.md) explains the source-only profile and the qualified inputs for native production.

## Usage

Requires Python 3.11 or later and [uv](https://docs.astral.sh/uv/).

```bash
uv sync --locked --no-editable --extra manuscript
uv run --locked --no-sync blakean --help
```

The `blakean` CLI exposes the research commands (`timing-atlas`,
`search-corpus`, `build-search-workspace`, and others). See the
[operating guide](docs/operating-guide.md) for command examples, custody
destinations, and the full verification gates. A public clone without the
retained research inputs can run the bounded source-only check:

```bash
uv run --locked --no-sync pytest -c pyproject.toml tests/test_publication_source_closure.py -q
```

## Verification

See the [operating guide](docs/operating-guide.md#verification) for installed software checks and coverage, and the [source-only Template check](docs/public-reproduction.md#pinned-template-source-only-check) for the local edition. GitHub Actions runs lint, formatting, type checks, and the source-only test profile; the full research suite requires the authorized retained fixtures.
