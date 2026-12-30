# Copyright (c) 2026 Daniel Ari Friedman
"""Build a local preview of the original destinations of links in retained sources."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
HISTORY = Path("research/history")
OVERVIEW = Path("docs/examples/output/figures/overview.png")
ARCHIVE = "Blakean_Federalism-1.0.0-rendering-inputs.zip"
EPOCHS = {
    "documentation-maintenance-20261103-preimage": "643dacb23d194e0ecd6cc07f9e3dddbedd26570f",
    "doi-review-v1-preimage": "a64f086c71b96c482ffff2f058f45238d403bcc6",
    "expansion-installed-preimage": "43159f21ea406451e9a14b5459b3a6fe6dcc7293",
    "main-alignment-20261029": "c64f6c9f3108625b8b65b62d7220be7cbcf7d62f",
    "paper-advancement-20261029": "c9952318459b4bcf0b59c23e171d1f8aafcb05d4",
    "public-release-20261103-preimage": "275b811c44476c3df1d836b897fd770e058526d7",
    "review-planning-20261030": "14f7e65903605390cdf0102df112e3b3796120b8",
    "visual-revision-20261102": "98b0816196cb728dbcc7912deb819148f6c587bd",
}
# The two archived guides each used these root paths relative to their own directory.
CORRECTIONS = {
    Path(directory) / source: Path(source)
    for directory in ("docs", "docs/manuscript")
    for source in ("docs/manuscript/README.md", "research/expansion-installed-20261028.json")
}


def git(*args: str) -> bytes:
    """Use only local, original Git objects."""
    return subprocess.check_output(
        ["git", "--no-replace-objects", *args],
        cwd=ROOT,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1"},
    )


def source_object(path: Path) -> str:
    """Map one missing archive path to a blob from the matching original tree."""
    relative = path.relative_to(HISTORY)
    epoch = relative.parts[0]
    if epoch in {"PRIVACY.md", "research"}:
        # visual-revision retained docs/PROJECT_STATUS.md one level higher.
        epoch = "visual-revision-20261102"
        source = relative
    else:
        source = relative.relative_to(epoch)
        if epoch == "visual-revision-20261102":
            source = Path("docs") / source
        if epoch == "main-alignment-20261029":
            source = CORRECTIONS.get(source, source)
    return f"{EPOCHS[epoch]}:{source.as_posix()}"


def write_file(root: Path, path: Path, data: bytes) -> None:
    if path.is_absolute() or ".." in path.parts or ".git" in path.parts:
        raise ValueError("Invalid preview path")
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as handle:
        handle.write(data)


def stage(preview: Path, archive: Path) -> None:
    """Copy tracked files to a new directory and materialize each named derivative."""
    if preview.is_relative_to(ROOT) or preview.is_symlink() or preview.exists():
        raise ValueError("Choose a fresh preview directory outside this checkout")
    record = json.loads((ROOT / "research/publication-20261103.json").read_bytes())
    expected = record["assets"][ARCHIVE]
    with archive.open("rb") as stream:
        if (
            archive.stat().st_size != expected["bytes"]
            or hashlib.file_digest(stream, "sha256").hexdigest() != expected["sha256"]
        ):
            raise ValueError("Rendering archive differs from the publication receipt")
        with zipfile.ZipFile(stream) as package:
            build(preview, package)


def build(preview: Path, package: zipfile.ZipFile) -> None:
    profile = yaml.safe_load((ROOT / "compliance_profile.yaml").read_bytes())
    targets = [Path(name) for name in profile["links"]["generated_prefixes"]]
    tracked = git("ls-files", "-z").decode().split("\0")[:-1]
    preview.mkdir(mode=0o700)
    for name in tracked:
        src = ROOT / name
        if src.is_symlink() or not src.resolve().is_relative_to(ROOT):
            raise ValueError("Unexpected link in source tree")
        write_file(preview, Path(name), src.read_bytes())
    for path in targets:
        if path == OVERVIEW:
            raster = subprocess.check_output(
                ["rsvg-convert", str(ROOT / "docs/assets/overview.svg")]
            )
            if raster[:8] != b"\x89PNG\r\n\x1a\n":
                raise ValueError("Expected PNG from rsvg-convert")
            write_file(preview, path, raster)
        elif path.parent == Path("docs/figures") and path.suffix in {".png", ".jpg"}:
            write_file(preview, path, package.read(f"paper/output/figures/{path.name}"))
        else:
            write_file(preview, path, git("cat-file", "blob", source_object(path)))
    print(f"Staged {len(tracked)} tracked files and {len(targets)} destinations under {preview}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", required=True, type=Path)
    parser.add_argument("--preview", required=True, type=Path)
    args = parser.parse_args()
    if args.preview.is_symlink():
        parser.error("A preview must not be a symlink")
    stage(args.preview.resolve(strict=False), args.archive)
