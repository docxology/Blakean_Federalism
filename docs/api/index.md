# API index — Blakean_Federalism

Hand-maintained index of the public CLI and Python module surface for version `1.0.0`. The overview and ownership boundaries are in [README.md](README.md); signatures, validation, and refusal behavior live in the linked source files under [`src/blakean_federalism/`](../../src/blakean_federalism/__init__.py).

## Package entry point

- `blakean_federalism.__version__` = `"1.0.0"` in [__init__.py](../../src/blakean_federalism/__init__.py).
- Console script `blakean = blakean_federalism.cli:app` declared in [pyproject.toml](../../pyproject.toml).

## CLI commands

| Command | Purpose | Source |
| --- | --- | --- |
| `blakean import-corpus` | Verify an upstream source and corpus pin and write a local projection | [src/blakean_federalism/cli.py](../../src/blakean_federalism/cli.py) |
| `blakean analyze` | Produce a source-bound concordance from the local projection | [src/blakean_federalism/cli_analysis.py](../../src/blakean_federalism/cli_analysis.py) |
| `blakean search-corpus` | Run literal term queries over the admitted corpus units | [src/blakean_federalism/cli_analysis.py](../../src/blakean_federalism/cli_analysis.py) |
| `blakean build-search-workspace` | Build a local search workspace from the projection | [src/blakean_federalism/cli_analysis.py](../../src/blakean_federalism/cli_analysis.py) |
| `blakean search-study` | Produce a separately scoped search study record | [src/blakean_federalism/cli_analysis.py](../../src/blakean_federalism/cli_analysis.py) |
| `blakean corpus-statistics` | Compute corpus statistics records | [src/blakean_federalism/cli_analysis.py](../../src/blakean_federalism/cli_analysis.py) |
| `blakean proximity-study` | Produce a proximity study record | [src/blakean_federalism/cli_proximity.py](../../src/blakean_federalism/cli_proximity.py) |
| `blakean assess-cases` | Read declared Decision cases and emit finite assessment records | [src/blakean_federalism/cli.py](../../src/blakean_federalism/cli.py) |
| `blakean experiment-cases` | Run intervention experiments on declared cases | [src/blakean_federalism/cli.py](../../src/blakean_federalism/cli.py) |
| `blakean compare-review` | Compare person-specific review procedures | [src/blakean_federalism/cli_review_comparison.py](../../src/blakean_federalism/cli_review_comparison.py) |
| `blakean timing-atlas` | Run the person-specific two-slice review timing atlas | [src/blakean_federalism/cli.py](../../src/blakean_federalism/cli.py) |
| `blakean prepare-evidence-review` | Prepare local evidence-review records | [src/blakean_federalism/cli_evidence_review.py](../../src/blakean_federalism/cli_evidence_review.py) |
| `blakean review-evidence` | Apply evidence-review decisions | [src/blakean_federalism/cli_evidence_review.py](../../src/blakean_federalism/cli_evidence_review.py) |
| `blakean plan-review` | Create request-pinned review plans | [src/blakean_federalism/review_planning_cli.py](../../src/blakean_federalism/review_planning_cli.py) |
| `blakean verify-review` | Verify review records | [src/blakean_federalism/review_planning_cli.py](../../src/blakean_federalism/review_planning_cli.py) |
| `blakean export-schemas` | Write a fresh Decision schema JSON file | [src/blakean_federalism/cli.py](../../src/blakean_federalism/cli.py) |
| `blakean export-summary` | Write aggregate-count CSV rows | [src/blakean_federalism/cli.py](../../src/blakean_federalism/cli.py) |
| `blakean build-workbench` | Write a local workbench from verified inputs | [src/blakean_federalism/cli.py](../../src/blakean_federalism/cli.py) |
| `blakean render-manuscript` | Prepare source-bound manuscript inputs and invoke the pinned template writers | [src/blakean_federalism/cli.py](../../src/blakean_federalism/cli.py) |

Command-specific arguments are listed by `blakean --help` and `blakean <command> --help`. Destinations under `analysis_output/` and other ignored custody paths are validated before writing.

## Key Python interfaces

| Interface | Signature | Source |
| --- | --- | --- |
| `report.build_workbench` | `(root: Path, corpus: Path, concordance_file: Path, readings: str = "research/scholarship-reading-0.13.0.json") -> Workbench` | [report.py](../../src/blakean_federalism/report.py) |
| `report.publish_workbench` | `(report: Workbench, destination: Path) -> Path` | [report.py](../../src/blakean_federalism/report.py) |
| `publication.prepare_publication` | `(root: Path, output: Path, report: Workbench, rasterizer: str) -> Path` | [publication.py](../../src/blakean_federalism/publication.py) |
| `publication_verification.verify_publication` | `(root: Path, stage: Path) -> dict[str, object]` | [publication_verification.py](../../src/blakean_federalism/publication_verification.py) |
| `models.Decision` | Frozen Pydantic model for entity, role, issuer, warrants, time, consequence, affected reach, enforcement, and contestation route | [models.py](../../src/blakean_federalism/models.py) |
| `models.CorpusPin` | Blake projection corpus pin re-export | [models.py](../../src/blakean_federalism/models.py) |

## Module inventory

91 modules under `src/blakean_federalism/`:

- [`__init__`](../../src/blakean_federalism/__init__.py)
- [`abstract_analysis`](../../src/blakean_federalism/abstract_analysis.py)
- [`abstract_analysis_models`](../../src/blakean_federalism/abstract_analysis_models.py)
- [`abstract_captions`](../../src/blakean_federalism/abstract_captions.py)
- [`abstract_corpus_figure`](../../src/blakean_federalism/abstract_corpus_figure.py)
- [`abstract_explanation`](../../src/blakean_federalism/abstract_explanation.py)
- [`abstract_layout`](../../src/blakean_federalism/abstract_layout.py)
- [`abstract_results`](../../src/blakean_federalism/abstract_results.py)
- [`abstract_sensitivity_inset`](../../src/blakean_federalism/abstract_sensitivity_inset.py)
- [`analysis_figures`](../../src/blakean_federalism/analysis_figures.py)
- [`analytical_abstracts`](../../src/blakean_federalism/analytical_abstracts.py)
- [`cli`](../../src/blakean_federalism/cli.py)
- [`cli_analysis`](../../src/blakean_federalism/cli_analysis.py)
- [`cli_evidence_review`](../../src/blakean_federalism/cli_evidence_review.py)
- [`cli_proximity`](../../src/blakean_federalism/cli_proximity.py)
- [`cli_review_comparison`](../../src/blakean_federalism/cli_review_comparison.py)
- [`comparison_publication`](../../src/blakean_federalism/comparison_publication.py)
- [`corpus`](../../src/blakean_federalism/corpus.py)
- [`corpus_statistics`](../../src/blakean_federalism/corpus_statistics.py)
- [`corpus_statistics_models`](../../src/blakean_federalism/corpus_statistics_models.py)
- [`evidence_review`](../../src/blakean_federalism/evidence_review.py)
- [`evidence_review_models`](../../src/blakean_federalism/evidence_review_models.py)
- [`federated_comparison_figure`](../../src/blakean_federalism/federated_comparison_figure.py)
- [`figure_style`](../../src/blakean_federalism/figure_style.py)
- [`illuminated_abstracts`](../../src/blakean_federalism/illuminated_abstracts.py)
- [`illuminated_readings`](../../src/blakean_federalism/illuminated_readings.py)
- [`illuminated_records`](../../src/blakean_federalism/illuminated_records.py)
- [`illuminated_sources`](../../src/blakean_federalism/illuminated_sources.py)
- [`illuminated_style`](../../src/blakean_federalism/illuminated_style.py)
- [`institutional_experiment_models`](../../src/blakean_federalism/institutional_experiment_models.py)
- [`institutional_experiments`](../../src/blakean_federalism/institutional_experiments.py)
- [`institutional_interventions`](../../src/blakean_federalism/institutional_interventions.py)
- [`institutional_review`](../../src/blakean_federalism/institutional_review.py)
- [`institutional_review_figure`](../../src/blakean_federalism/institutional_review_figure.py)
- [`institutional_review_models`](../../src/blakean_federalism/institutional_review_models.py)
- [`institutions`](../../src/blakean_federalism/institutions.py)
- [`manuscript`](../../src/blakean_federalism/manuscript.py)
- [`method_provenance`](../../src/blakean_federalism/method_provenance.py)
- [`models`](../../src/blakean_federalism/models.py)
- [`observations`](../../src/blakean_federalism/observations.py)
- [`pressure_publication`](../../src/blakean_federalism/pressure_publication.py)
- [`proximity_figure`](../../src/blakean_federalism/proximity_figure.py)
- [`proximity_study`](../../src/blakean_federalism/proximity_study.py)
- [`publication`](../../src/blakean_federalism/publication.py)
- [`publication_abstracts`](../../src/blakean_federalism/publication_abstracts.py)
- [`publication_body`](../../src/blakean_federalism/publication_body.py)
- [`publication_contract`](../../src/blakean_federalism/publication_contract.py)
- [`publication_evidence`](../../src/blakean_federalism/publication_evidence.py)
- [`publication_figures`](../../src/blakean_federalism/publication_figures.py)
- [`publication_frontmatter`](../../src/blakean_federalism/publication_frontmatter.py)
- [`publication_models`](../../src/blakean_federalism/publication_models.py)
- [`publication_profiles`](../../src/blakean_federalism/publication_profiles.py)
- [`publication_sources`](../../src/blakean_federalism/publication_sources.py)
- [`publication_verification`](../../src/blakean_federalism/publication_verification.py)
- [`report`](../../src/blakean_federalism/report.py)
- [`review_audit_provenance`](../../src/blakean_federalism/review_audit_provenance.py)
- [`review_comparison`](../../src/blakean_federalism/review_comparison.py)
- [`review_comparison_figure`](../../src/blakean_federalism/review_comparison_figure.py)
- [`review_comparison_run`](../../src/blakean_federalism/review_comparison_run.py)
- [`review_inputs`](../../src/blakean_federalism/review_inputs.py)
- [`review_planning`](../../src/blakean_federalism/review_planning.py)
- [`review_planning_cli`](../../src/blakean_federalism/review_planning_cli.py)
- [`review_pressure`](../../src/blakean_federalism/review_pressure.py)
- [`review_pressure_cli`](../../src/blakean_federalism/review_pressure_cli.py)
- [`review_pressure_figure`](../../src/blakean_federalism/review_pressure_figure.py)
- [`review_pressure_models`](../../src/blakean_federalism/review_pressure_models.py)
- [`review_pressure_run`](../../src/blakean_federalism/review_pressure_run.py)
- [`review_publication`](../../src/blakean_federalism/review_publication.py)
- [`review_timing`](../../src/blakean_federalism/review_timing.py)
- [`review_timing_captions`](../../src/blakean_federalism/review_timing_captions.py)
- [`review_timing_cli`](../../src/blakean_federalism/review_timing_cli.py)
- [`review_timing_contrasts`](../../src/blakean_federalism/review_timing_contrasts.py)
- [`review_timing_exports`](../../src/blakean_federalism/review_timing_exports.py)
- [`review_timing_figure`](../../src/blakean_federalism/review_timing_figure.py)
- [`review_timing_grid`](../../src/blakean_federalism/review_timing_grid.py)
- [`review_timing_inputs`](../../src/blakean_federalism/review_timing_inputs.py)
- [`review_timing_models`](../../src/blakean_federalism/review_timing_models.py)
- [`review_timing_protection_figure`](../../src/blakean_federalism/review_timing_protection_figure.py)
- [`review_timing_readiness_figure`](../../src/blakean_federalism/review_timing_readiness_figure.py)
- [`review_timing_receipts`](../../src/blakean_federalism/review_timing_receipts.py)
- [`review_timing_run`](../../src/blakean_federalism/review_timing_run.py)
- [`search`](../../src/blakean_federalism/search.py)
- [`search_figure`](../../src/blakean_federalism/search_figure.py)
- [`search_models`](../../src/blakean_federalism/search_models.py)
- [`search_study`](../../src/blakean_federalism/search_study.py)
- [`search_workspace`](../../src/blakean_federalism/search_workspace.py)
- [`storage`](../../src/blakean_federalism/storage.py)
- [`timing_publication`](../../src/blakean_federalism/timing_publication.py)
- [`workbench_analysis_view`](../../src/blakean_federalism/workbench_analysis_view.py)
- [`workbench_models`](../../src/blakean_federalism/workbench_models.py)
- [`workbench_view`](../../src/blakean_federalism/workbench_view.py)
