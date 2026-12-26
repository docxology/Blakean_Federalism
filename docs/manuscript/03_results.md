# Results and tracked artifacts

The tracked public edition is [Blakean_Federalism.pdf](../../Blakean_Federalism.pdf), identified by [publication.json](../../publication.json) at version `1.0.0`: 76 pages, 11,412,409 bytes, SHA-256 `14be777acc438a12b0b0077fe26aa0d0c57e7d8505274dfa30c3c1f05e809c52`, DOI `10.5281/zenodo.23900617`, and GitHub release `v1.0.0`. The publication record also binds the native template commit, the Blake SDK version and commit, and the distribution scope.

The repository records a 1.0.0 qualification of 821 tests, separate application and tools coverage floors of 90% and 60%, strict typing, lint, and formatting checks in [../public-reproduction.md](../public-reproduction.md) and [../operating-guide.md](../operating-guide.md). These are recorded historical qualifications attached to their source and inputs; this repository-standard adoption does not re-run or relabel them. The bounded public source-only check covers three tests against a checkout without `local_data/` or `analysis_output/`.

Domain figures, graphical abstracts, and rendered PDF/HTML outputs are produced from pinned source and rendering inputs. Rendered outputs belong under `output/manuscript/` (ignored) for the standard check, or under the documented publication stage for native production; they are regenerated, not hand-edited.
