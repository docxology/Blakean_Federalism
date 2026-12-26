# Methods and repository structure

The repository keeps the authored manuscript, manuscript configuration, bibliography, application source under `src/blakean_federalism/`, tests under `tests/`, tools under `tools/`, dated research records under `research/`, and documentation under `docs/`. The manuscript's metadata is declared in [config.yaml](config.yaml) with version `1.0.0`; the bibliography is [references.bib](references.bib).

## Two manuscript source surfaces

The original template-driven sources are [states-change.md](states-change.md) and [preamble.md](preamble.md). They retain template placeholders (for example the source-units count token and figure-caption tokens) that are resolved only by the pinned native production pipeline using authorized retained inputs. They are preserved intact and are not listed in the `files` entry of [config.yaml](config.yaml).

For offline standard compliance, `config.yaml` lists six placeholder-free repository-standard sections (`00_abstract.md` through `99_references.md`). These summarize the paper and repository from tracked facts and render deterministically with `scripts/render_manuscript.py`; they are not a substitute for the token-driven article or for the published 1.0.0 PDF. The full reader build from the public deposit and the native production contract are described in [README.md](README.md).

## Verification and custody

Verification uses real tracked files and the repository's actual CLI and test entry points. The bounded source-only profile checks the publication source closure and runs three tests; the full research qualification uses authorized retained fixtures and recorded analytical producers. Native manuscript production invokes the pinned template `PDFRenderer` and `WebRenderer` writers through `tools/template_render.py`, and earlier outputs and failures are preserved rather than relabelled. Exact commands and what each proves are recorded in [../verification.md](../verification.md) and [../operating-guide.md](../operating-guide.md).
