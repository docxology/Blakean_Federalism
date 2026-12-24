# Blakean Federalism application interfaces

The wheel installs `blakean`, which calls
[`blakean_federalism.cli:app`](../../src/blakean_federalism/cli.py).
[Project metadata](../../pyproject.toml) declares Python 3.11 or newer. The
[operating guide](../operating-guide.md) describes the qualified checkout runtime.
`blakean_federalism.__init__` exposes the version. Python interfaces live in the
owning modules below, with their signatures and validation in the linked source.

The maintained build declares the exact shared SDK source in its wheel metadata
(`blake @ git+https://github.com/docxology/blake.git@263d7c83abe6f1309a64af3285a683c1b7672269`),
so a freshly built wheel resolves the qualified Blake pin rather than an
unclaimed index name. The already-published 1.0.0 wheel predates that metadata
correction and only declares `blake>=0.7.0`; install that release from a
repository checkout with `uv sync --locked`, not by installing the wheel alone.

## Command map

| Command | Inputs and outputs |
| --- | --- |
| `import-corpus` | Takes a verified upstream source and corpus pin and writes a new local projection. Reads and text custody follow the [corpus guide](../corpus-search.md). |
| `analyze`, `search-corpus`, `build-search-workspace` | Read the local projection and produce concordance or search results, or a local workspace. Saved queries and literal search are separate entry points. See [search operations](../corpus-search.md). |
| `search-study`, `corpus-statistics`, `proximity-study` | Produce separately scoped corpus analysis records. Consult each operation's source and [research scope](../RESEARCH_STATUS.md) before interpreting a count. |
| `assess-cases`, `experiment-cases`, `compare-review`, `timing-atlas` | Read declared case and procedure inputs and emit finite comparison records. See [institutional design](../institutional-design.md) and the [timing atlas](../research/review-timing-atlas.md). |
| `prepare-evidence-review`, `review-evidence`, `plan-review`, `verify-review` | Prepare or verify local review records. See [review planning](../research/review-planning.md) for fresh-output and retained-batch boundaries. |
| `export-schemas`, `export-summary` | Write a fresh Decision schema JSON or aggregate-count CSV. Summary output uses `CountRow` fields and excludes concordance contexts and quotations. |
| `build-workbench`, `render-manuscript` | Write a local workbench or a new manuscript stage from verified research inputs. The manuscript command needs the source checkout, manuscript extras, and a separately prepared pinned Template runtime. See the [workbench guide](../research-workbench.md) and [native manuscript route](../manuscript/README.md). |

The CLI help lists command-specific arguments. Pass new destinations as required
by each command. Commands that require an ignored directory validate that path
against the checkout. Keep corpus material and context-bearing output in their
local custody boundary. See [corpus custody](../../PRIVACY.md).

## Python module contracts

- [`models`](../../src/blakean_federalism/models.py) defines `Decision` and
  specializes Blake's `Concordance`. It exposes Blake's `ProjectionCorpusPin`
  as `CorpusPin` and imports the shared `QuerySpec`, `CountRow`, and
  `ResearchError` types. Commands parse JSON with the corresponding schemas.
  The installed schema export describes `Decision` only.
- [`corpus`](../../src/blakean_federalism/corpus.py) exposes Blake's projection
  helpers and defines Federalism's concordance wrapper.
  [`search`](../../src/blakean_federalism/search.py) and
  [`search_models`](../../src/blakean_federalism/search_models.py) expose Blake's
  literal-query interfaces. See [shared methods](../shared-methods.md) for the
  public Blake SDK boundary.
- [`report.build_workbench`](../../src/blakean_federalism/report.py) returns a
  `Workbench` from a verified local projection and source-bound concordance.
  `report.publish_workbench` writes the prepared workbench to a new destination.
  This preparation/publish pair is used by the local CLI.
- [`publication.prepare_publication`](../../src/blakean_federalism/publication.py)
  writes a native manuscript stage and returns its path.
  [`publication_verification.verify_publication`](../../src/blakean_federalism/publication_verification.py)
  reads the stage and returns a verification record. These native interfaces
  use the [pinned workflow](../manuscript/README.md); the
  [public source-only fixture](../public-reproduction.md#pinned-template-source-only-check)
  checks a smaller, separately scoped render.

Corpus/search commands and manuscript preparation need their declared inputs.
Use the [public verification profiles](../public-reproduction.md) to distinguish
installed source checks, the retained reader, and full native reproduction.
