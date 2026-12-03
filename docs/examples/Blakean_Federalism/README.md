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
