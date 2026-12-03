# Source-only publication check

Follow the [pinned Template source-only check](../../public-reproduction.md#pinned-template-source-only-check)
to verify the tracked article's checksum, byte length, and page count and to
render the short verification note in PDF and HTML. [Preparation](prepare.py)
reads the [publication record](../../../publication.json), rasterizes the
[tracked overview](../../assets/overview.svg), and stages the
[note source](note-source/00_scope.md) in a disposable project. The note uses
the publication record and overview without corpus or plate-image access.

The 76-page PDF identified by the check is the [published edition](../../../Blakean_Federalism.pdf).
To render the complete article from deposited inputs, follow the
[public deposit reader instructions](../../manuscript/README.md#reader-build-from-the-public-deposit).

## Verification note source

Preparation stages these six files under `docs/manuscript` in the disposable
project.

- [Scope](note-source/00_scope.md), [local check](note-source/01_local_check.md),
  and [references section](note-source/99_references.md) make up the note.
- The [configuration](note-source/config.yaml) and
  [preamble](note-source/preamble.md) set the document metadata and layout.
- The [bibliography](note-source/references.bib) supplies the cited records.

Keep navigation and contributor guidance at this level because preparation
copies and indexes the complete `note-source` folder. See the
[fixture guidance](AGENTS.md) for verification after changing these inputs.
