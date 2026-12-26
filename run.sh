#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
PYTHON="${PYTHON:-python3}"

# Version consistency uses only the Python standard library.
"$PYTHON" scripts/check_versioning.py

# Manuscript validation needs PyYAML. Prefer the caller's environment; with uv,
# run: uv run --locked --no-sync --with pyyaml bash run.sh
if "$PYTHON" -c "import yaml" >/dev/null 2>&1; then
  "$PYTHON" scripts/render_manuscript.py --root . --validate-only
else
  echo "run.sh: PyYAML unavailable; skipping manuscript validation (use a Python with pyyaml or uv --with pyyaml)" >&2
fi

if [ -d tests ] && "$PYTHON" -c "import pytest" >/dev/null 2>&1; then
  "$PYTHON" -m pytest -c pyproject.toml tests/test_publication_source_closure.py -q
else
  echo "run.sh: pytest unavailable in $PYTHON; use 'uv sync --locked --no-editable --extra manuscript' and 'uv run --locked --no-sync pytest -c pyproject.toml tests/test_publication_source_closure.py -q'" >&2
fi
