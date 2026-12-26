# Verification — Blakean_Federalism

Verification is split into an offline source-only profile that a public clone can run, the docxology repository-standard checks, and the full research qualification that requires authorized retained fixtures. Record new results against the exact source and inputs; do not relabel an older pass.

## Public source-only profile

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/). The pinned project lock selects the Blake SDK Git source and manuscript extras:

```bash
uv sync --locked --no-editable --extra manuscript
uv run --locked --no-sync blakean --help
uv run --locked --no-sync pytest -c pyproject.toml tests/test_publication_source_closure.py -q
```

The source-only test file exercises the publication source closure with real tracked files and refusal controls. It does not require `local_data/` or `analysis_output/`. On 2026-12-25 the current checkout reported `5 passed in 0.38s`; [public-reproduction.md](public-reproduction.md) records the earlier source-only snapshot that passed three tests.

## Repository-standard checks

The manuscript helper scripts require PyYAML in the Python environment used to run them. In a checkout with `uv`, use `uv run --locked --no-sync --with pyyaml python scripts/...`, or use a Python environment that has PyYAML installed (for example the docxology standard virtual environment).

```bash
python scripts/check_versioning.py
python scripts/render_manuscript.py --root . --validate-only
python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
python scripts/render_manuscript.py --root . --check
```

Rendered output under `output/manuscript/` is ignored and regenerable. `--check` verifies source and output SHA-256 digests against `output/manuscript/render_manifest.json`.

Run the docxology compliance audit from a checkout of `docxology/template_docxology_public`:

```bash
python scripts/check_compliance.py --root /path/to/Blakean_Federalism
```

## Lint, format, and type checks

CI runs these on `src`, `tests`, and `tools`:

```bash
uv run --locked --no-sync ruff check src tests tools
uv run --locked --no-sync ruff format --check src tests tools
uv run --locked --no-sync basedpyright
```

## Full research qualification (authorized retained fixtures only)

The complete installed suite and coverage gates require the authorized retained research inputs described in [PRIVACY.md](../PRIVACY.md) and [PROJECT_STATUS.md](PROJECT_STATUS.md). Run them in an isolated worktree with an external unused `COVERAGE_FILE`:

```bash
: "${COVERAGE_FILE:?Select an unused external coverage database}"
export COVERAGE_FILE
BLAKE_APP_PACKAGE_DIR="$(uv run --locked --no-sync python -c 'from pathlib import Path; import blakean_federalism; print(Path(blakean_federalism.__file__).resolve().parent)')"
uv run --locked --no-sync pytest -c pyproject.toml tests -q \
  --cov=blakean_federalism --cov=tools --cov-branch --cov-report=term-missing
uv run --locked --no-sync coverage report --data-file "$COVERAGE_FILE" \
  --include "$BLAKE_APP_PACKAGE_DIR/*" --fail-under 90
uv run --locked --no-sync coverage report --data-file "$COVERAGE_FILE" \
  --include "$PWD/tools/*" --fail-under 60
```

Missing-fixture errors in a public clone are not a passing qualification. The 821-test published qualification and separate 90%/60% floors are recorded in [operating-guide.md](operating-guide.md) and [public-reproduction.md](public-reproduction.md) and stay attached to their original source and inputs.

## What each surface proves

| Surface | Verified by | Proves |
| --- | --- | --- |
| Source-only closure | `pytest -c pyproject.toml tests/test_publication_source_closure.py -q` | Public tracked source can be checked without retained fixtures |
| Version consistency | `python scripts/check_versioning.py` | `pyproject.toml`, `CITATION.cff`, and newest `CHANGELOG.md` heading agree on `1.0.0` |
| Manuscript standard sections | `render_manuscript.py --validate-only` and `--check` | Listed sections exist, are inside `docs/manuscript/`, contain no unresolved placeholders, and match the render manifest |
| Documentation standard | `check_compliance.py --root ...` | Required root/docs/manuscript/api/guides/tests/CI/versioning surfaces are present |
| Native and full qualification | Pinned workflow and retained-fixture suite | Separate source, software, native-output, and publication claims; see [manuscript/README.md](manuscript/README.md) |
