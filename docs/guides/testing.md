# Testing

Tests live under `tests/` and use real tracked files, crafted temporary fixtures, and refusal controls; mocking the behavior under test is not used for conformance-critical paths.

## Source-only profile

The public source-only snapshot runs:

```bash
uv run --locked --no-sync pytest -c pyproject.toml tests/test_publication_source_closure.py -q
```

This profile checks the publication source closure without `local_data/` or `analysis_output/`; on 2026-12-25 the current checkout reported `5 passed in 0.38s`. [../public-reproduction.md](../public-reproduction.md) records the earlier passed snapshot result of three tests.

## Full suite

The complete suite is run with the retained research inputs available:

```bash
uv run --locked --no-sync pytest -c pyproject.toml tests -q \
  --cov=blakean_federalism --cov=tools --cov-branch --cov-report=term-missing
```

The 1.0.0 published qualification records 821 tests with separate 90% application and 60% tools coverage floors. Missing-fixture failures in a public clone are not a successful qualification; preserve earlier results and produce a fresh epoch for changed inputs.

## CI

`.github/workflows/ci.yml` installs the locked environment, runs Ruff lint and format checks, basedpyright, the source-only test profile, and the repository-standard version and manuscript validation. Keep tests deterministic and offline.
