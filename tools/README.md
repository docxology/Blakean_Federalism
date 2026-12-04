# Publication and research tools

## Public readers

Use [`stage_published_reader.py`](stage_published_reader.py) to stage the complete v1.0.0 article from the checksum-verified public deposit. The [deposit reader recipe](../docs/manuscript/README.md#reader-build-from-the-public-deposit) covers the official archive, disposable worktree, and pinned Template commands. From the repository root, inspect the staging arguments with:

```bash
python3 tools/stage_published_reader.py --help
```

Use the [source-only verification recipe](../docs/public-reproduction.md#pinned-template-source-only-check) to check the local PDF identity and render the shorter verification note.

## Native production and audits

| Tool | Workflow |
| --- | --- |
| [`acquire_manuscript.py`](acquire_manuscript.py) | Verifies and recovers the manifest-selected manuscript assets into ignored storage. Read [privacy and custody](../PRIVACY.md) before acquiring inputs. |
| [`template_render.py`](template_render.py) | Runs the pinned writers on prepared inputs through the installed `blakean render-manuscript` command. Follow the [native source and runtime contract](../docs/manuscript/README.md#current-source-and-runtime-contract) for a new epoch. |
| [`audit_institutional_review.py`](audit_institutional_review.py) | Evaluates review cases against hash-bound baseline decisions and writes a report and receipt in a fresh directory. |
| [`audit_review_timing.py`](audit_review_timing.py) | Runs the timing atlas through the application CLI. The [timing recipe](../docs/operating-guide.md#timing-analysis) describes the pinned inputs and fresh destination. |

See the [folder guidance](AGENTS.md) before changing a tool.
