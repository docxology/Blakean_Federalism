# Manuscript rendering

## Canonical token-driven sources

The article is authored in [../manuscript/states-change.md](../manuscript/states-change.md) with [../manuscript/preamble.md](../manuscript/preamble.md), [../manuscript/notation.md](../manuscript/notation.md), [../manuscript/references-and-rights.md](../manuscript/references-and-rights.md), and [../manuscript/references.bib](../manuscript/references.bib). The token-driven article retains placeholders such as `{{SOURCE_UNITS}}` and figure-caption tokens resolved by the pinned native Template pipeline with authorized retained inputs. The full public reader edition is built from the checksum-bound 1.0.0 deposit as described in [../manuscript/README.md](../manuscript/README.md).

## Repository-standard offline sections

`docs/manuscript/config.yaml` lists six placeholder-free repository-standard sections (`00_abstract.md` through `99_references.md`) that summarize the paper and repository from tracked facts. They are rendered deterministically offline, independent of the token-driven article and the published PDF. `scripts/render_manuscript.py` validates that every listed section exists, is non-empty, stays inside `docs/manuscript/`, and contains no unresolved token placeholder.

```bash
python scripts/render_manuscript.py --root . --validate-only
python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
python scripts/render_manuscript.py --root . --check
```

Rendered output belongs under `output/manuscript/` (ignored) and includes a deterministic `render_manifest.json` with SHA-256 digests of sources, bibliography, config, and outputs. Never hand-edit rendered outputs; regenerate them. Figure assets are staged from the public deposit or native inputs; see [../manuscript/figures/README.md](../manuscript/figures/README.md).
