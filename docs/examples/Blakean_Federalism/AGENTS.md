# Public verification fixture guidance

This guide applies to [prepare.py](prepare.py) and the inputs under
[note-source/](note-source/00_scope.md). The [fixture README](README.md)
gives the reader entry points.

Preserve the note's bounded claim. Preparation checks the tracked PDF against
[publication.json](../../../publication.json), stages the overview, and
copies and indexes the entire note-source directory in the disposable project.
Keep contributor guidance beside that directory so the fixture stages only
its intended files. Changes to note-source, preparation, or the staged image
require the [pinned source-only verification](../../public-reproduction.md#pinned-template-source-only-check)
and a fresh provenance check.

Use the [public deposit reader](../../manuscript/README.md#reader-build-from-the-public-deposit)
to render the complete article. Use the [native guide](../../manuscript/README.md)
to determine which retained inputs a new analytical run requires.
