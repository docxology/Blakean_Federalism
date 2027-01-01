# Maintenance and evidence boundaries

The public [1.0.0 edition](https://doi.org/10.5281/zenodo.23900617) and
[GitHub release](https://github.com/docxology/Blakean_Federalism/releases/tag/v1.0.0)
are complete. [Publication facts](../publication.json) and
[the Public installation/readback receipt](../research/publication-20261103.json)
bind that event. [Project status](PROJECT_STATUS.md) owns unresolved research
and bounded next work.

## Current instructions and source identities

[The documentation map](README.md) routes current workflows.
The [dated maintenance binding](../research/documentation-maintenance-20261103.json)
inventories every tracked `docs/` file and this correction set. Later changes
need their own checks; this record is not a perpetual clean-main certificate.

`research/current-source.json` and the earlier documentation/verification maps
identify named release or qualification epochs. They are retained records,
rather than maps silently regenerated after every README commit. The release
tag, deposited source map and rendering-input archive identify the original
published producer. Current `main` may contain later maintenance.

## Edition records

The development version uses `YYYY.M.D` for the software and six-section
repository summary. A new version carries no release date or DOI. The paper's
preferred citation remains unchanged. For the 1.0.0 metadata as it stood
before this migration, see [CITATION.cff](releases/v1.0.0/CITATION.cff),
[CodeMeta](releases/v1.0.0/codemeta.json), [Zenodo](releases/v1.0.0/.zenodo.json)
and the [previous manuscript configuration](releases/v1.0.0/config.yaml).
These copies document the migration. The public deposit still supplies the
original native inputs and edition metadata for the full reader.
Then-private or unpublished labels in a frozen input describe that production
epoch; public visibility and publication are established by the release receipt.
A documentation correction does not rerender or republish the paper.

## Preview retained links

A clean checkout keeps each historical excerpt exactly as recorded. Its relative
links describe the original repository tree. To read the missing destinations
locally, use a full Git clone, Python 3.11 or newer with PyYAML, `rsvg-convert` and
the [published rendering archive](manuscript/README.md#reader-build-from-the-public-deposit).
Choose a new directory outside your checkout.

```bash
python scripts/stage_link_preview.py --archive "$ZIP" --preview ../Federalism-preview
```

Open `README.md` in the preview. The script copies tracked files and
materializes only the exact destinations listed under `links.generated_prefixes`
in [the compliance profile](../compliance_profile.yaml). It retrieves 230 files
from eight original local Git trees, verifies the public archive before reading
30 figures, and renders the example diagram from the tracked SVG. A clean clone
still reports a generated-link warning until those files are staged.

Two archived guides in `main-alignment-20261029` used repository paths relative
to the guide directory. The preview supplies the original
[manuscript guide](https://github.com/docxology/Blakean_Federalism/blob/c64f6c9f3108625b8b65b62d7220be7cbcf7d62f/docs/manuscript/README.md)
and [expansion record](https://github.com/docxology/Blakean_Federalism/blob/c64f6c9f3108625b8b65b62d7220be7cbcf7d62f/research/expansion-installed-20261028.json)
at both requested locations. The archive text stays untouched. Those targets
serve the tracked excerpts only. Use a full checkout at the corresponding
commit for deeper historical navigation.

Keep this local preview private and outside the source tree. Third-party
terms still apply. Use the published reader workflow for the full paper.

## Core methods and application policy

Public [Blake](https://github.com/docxology/blake) owns reusable corpus custody,
portable schemas, matching, statistics, intervals, composition, hierarchy and
review methods. The applications own their vocabularies, contextual decisions,
source groupings, domain models and manuscripts. The sibling application is
independent. Generic manuscript hydration, numbering and native writers belong
to [docxology/template](https://github.com/docxology/template).

Federalism delegates corpus mathematics and custody to Blake. The unused
statistics re-export and bootstrap ReportLab body renderer have been removed
from active source. Use the installed `blakean render-manuscript` command and
its pinned-template worker. [The maintenance qualification](../research/methods-retirement-20261103.json)
accounts for the retired tests and changed producer closure; exact preimages
remain in [historical custody](../research/history/documentation-maintenance-20261103-preimage/manifest.json).

## Branches and retained worktrees

Completed integration branches were inventoried against main and retired after
their exact tips were preserved in local recovery refs and a verified Git bundle.
The former branch names do not designate active development work. The recovery
namespace is `refs/archive/documentation-maintenance-20261103/`; custody receipts
and bundles remain in the selected workspace and are not uploaded as research data.

The historical archive plan refused removal of shared-store worktrees.
This repository retains seven locked review worktrees and one detached integration worktree; their heads,
ignored fixtures, environments and output epochs remain preserved. No lock was
removed and no manual filesystem deletion bypassed the refusal. Reuse current
main for new work; a worktree-retirement unit requires a supported custody-aware
method before these protected copies can be removed.

## Checks and remaining gates

Documentation checks cover relative targets, staged native-figure exceptions,
current CLI names/options, version/DOI/signpost consistency, retained record
identities and immutable published bytes. Real CLI help/refusal and the documented
source-only profile are recorded separately from fixture-dependent full suites.

No new native render, specialist scientific review, source-wide adjudication,
image census, third-party relicensing or accessibility certification is implied.
Existing failures and the budgets/owners in [project status](PROJECT_STATUS.md)
remain explicit. New source, data, analysis, native output and publication each
require the evidence appropriate to that changed object.

## Current PDF dependency and archived locks

The maintained lock selects pypdf 7.2.0, identified by the
[upstream release](https://github.com/py-pdf/pypdf/releases/tag/7.2.0).
The SDK and other package selections are unchanged. The installed maintenance
gate in `tests/test_publication_source_closure.py` verifies that the installed
pypdf matches the maintained lock, and the
[dependency qualification](../research/dependency-maintenance-20261224.json)
records the full installed suite and quality gates for that selection.

The three older `research/history/*/uv.lock` files are no longer tracked in
Git. Their historical producer bytes remain identified by exact SHA-256, byte
length and prior Git blob id in the
[snapshot lockfile provenance](../research/snapshot-lockfile-retirement-20270101.json)
and existing dated source maps. Retiring those embedded lockfiles removes their
historical Dependabot alert paths without dismissing findings or changing the
maintained root lock. The archived `pyproject.toml` manifests remain frozen under
the Dependabot ignore rules; reproducing a historical runtime is a separately
scoped task that can restore a lock from the recorded digest. Use the maintained
root lock for current work.

## Installed-source and coverage checks

A release wheel and an application Git pin can contain different captured
build metadata despite sharing a version label. This maintenance checks the
applications against their exact selected Git source and declared force-includes;
a comparison to a later release wheel is not interchangeable. The initial
comparison and a diagnostic that read the core checkout are preserved as
unqualified attempts, not evidence of a reproduced SDK defect. Both normal
installed source/resource sets pass the corrected exact-pin check.

After normal installation, use explicit --no-sync commands. Coverage retains
all raw child-process counters, including intentionally changed fixture sources,
while qualification reports select the complete current installed package and
checkout tools roots. Changed fixtures remain separate source identities.
