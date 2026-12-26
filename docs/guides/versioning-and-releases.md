# Versioning and releases

`Blakean_Federalism` uses Semantic Versioning. The current version is `1.0.0`, consistent across:

1. `pyproject.toml` → `[project].version` (`1.0.0`) and `src/blakean_federalism/__init__.py` `__version__`
2. `CITATION.cff` → `version: "1.0.0"` with the author-approved DOI and license metadata
3. `CHANGELOG.md` → newest released heading `## [1.0.0] - 2026-11-03 — public release`, with `## [Unreleased]` kept for ongoing maintenance

Check consistency with:

```bash
python scripts/check_versioning.py
```

Before a release: keep code, docs, manuscript, tests, and `CHANGELOG.md` in sync; add release notes under `docs/releases/`; record validation evidence; and tag only with maintainer authorization. The author-approved 1.0.0 edition and its DOI `10.5281/zenodo.23900617` bind the approved PDF bytes and release archive. Never move or delete tags or minted DOIs, and never relabel an older native or qualification receipt.

`CITATION.cff` records the public distribution terms honestly: `license: LicenseRef-Proprietary` reflects the reserved authored-research rights in [LICENSE](../../LICENSE) and [LICENSE-PAPER.md](../../LICENSE-PAPER.md), while upstream Blake software retains MIT. Public distribution does not grant a general reuse license.
