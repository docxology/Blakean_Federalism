# Copyright (c) 2026 Daniel Ari Friedman
"""Real synthetic archives exercise the public reader staging tool."""

import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

import pytest

from tools.stage_published_reader import stage

ARCHIVE_NAME = "Blakean_Federalism-1.0.0-rendering-inputs.zip"
PARTS = {
    "00_graphical_abstracts.md": (
        "![Graphic](../figures/graphic.png){#fig:graphic}\n",
        "paper/manuscript/00_graphical_abstracts.md",
    ),
    "01_notation.md": ("Notation.\n", "paper/manuscript/01_notation.md"),
    "states-change.md": (
        "States change at {{VALUE}}.\n::: {.definition #def:state}\n",
        "paper/manuscript/states-change.md",
    ),
    "references-and-rights.md": (
        "Rights.\n",
        "paper/manuscript/references-and-rights.md",
    ),
    "90_atlas.md": ("Atlas.\n", "paper/manuscript/90_atlas.md"),
}
FIXED_MEMBERS = {
    "paper/manuscript/preamble.md": "Preamble.\n",
    "paper/manuscript/references.bib": "@article{example, title={Example}}\n",
    "paper/manuscript/config.yaml": json.dumps(
        {
            "paper": {"cover": {"image": "graphics/cover.png"}, "description": "Original"},
            "publication": {},
        }
    ),
    "paper/output/web/_combined_manuscript.md": "States change at 42.\n",
    "paper/output/figures/graphic.png": "graphic-bytes",
    "paper/output/figures/cover.png": "cover-bytes",
}


def build_release(
    root: Path,
    *,
    states_change: str | None = None,
    manifest: str = "valid",
) -> tuple[Path, str]:
    members = {path: text for text, path in PARTS.values()}
    if states_change is not None:
        members["paper/manuscript/states-change.md"] = states_change
    members.update(FIXED_MEMBERS)
    encoded = {name: text.encode() for name, text in members.items()}
    digests = {name: hashlib.sha256(data).hexdigest() for name, data in encoded.items()}
    if manifest == "member_hash":
        digests["paper/manuscript/01_notation.md"] = "0" * 64
    elif manifest == "member_names":
        digests["paper/manuscript/extra.md"] = "0" * 64
    archive = root / ARCHIVE_NAME
    with ZipFile(archive, "w") as package:
        package.writestr("BUNDLE-MANIFEST.json", json.dumps(digests))
        for name, data in encoded.items():
            package.writestr(name, data)
    archive_bytes = archive.read_bytes()
    digest = hashlib.sha256(archive_bytes).hexdigest()
    receipt = root / "research" / "publication-20261103.json"
    receipt.parent.mkdir()
    receipt.write_text(
        json.dumps(
            {
                "release_tag": "v1.0.0",
                "assets": {
                    ARCHIVE_NAME: {"sha256": digest, "bytes": len(archive_bytes)},
                },
            }
        )
    )
    return archive, digest


def test_stages_verified_archive_into_expected_files(tmp_path: Path) -> None:
    archive, digest = build_release(tmp_path)

    stage(tmp_path, archive, digest)

    output = tmp_path / "output"
    assert (output / "manuscript" / "00_graphical_abstracts.md").is_file()
    assert (output / "manuscript" / "01_notation.md").read_text() == "Notation.\n"
    assert (output / "manuscript" / "02_states-change.md").read_text() == (
        "States change at 42.\n::: {.definition #def:state}\n"
    )
    assert (output / "manuscript" / "90_references-and-rights.md").is_file()
    assert (output / "manuscript" / "91_atlas.md").is_file()
    assert (output / "manuscript" / "preamble.md").is_file()
    assert (output / "manuscript" / "references.bib").is_file()
    config = json.loads(
        (output / "manuscript" / "config.yaml")
        .read_text()
        .removeprefix("# Generated manuscript ordering\n")
    )
    assert config["paper"]["description"] == (
        "Reader build from checksum-verified public v1.0.0 rendering inputs."
    )
    assert config["publication"]["release_status"] == "Reader build of the published 1.0.0 edition"
    assert (output / "figures" / "graphic.png").read_bytes() == b"graphic-bytes"
    assert (output / "figures" / "cover.png").read_bytes() == b"cover-bytes"
    registry = json.loads((output / "figures" / "figure_registry.json").read_text())
    assert registry == {
        "schema_version": 1,
        "figures": [{"label": "fig:graphic", "filename": "graphic.png", "alt_text": "Graphic"}],
    }
    claims = json.loads((output / "data" / "formalism-claim-ledger.json").read_text())
    assert claims == {
        "claims": [
            {
                "claim_id": "retained-formalism-def:state",
                "kind": "citation",
                "value": "def:state",
                "artifact_path": "output/manuscript/02_states-change.md",
            }
        ]
    }
    values = (output / "data" / "retained-reader-values.csv").read_text()
    assert "value,source" in values
    assert "42,02_states-change.md" in values


def test_refuses_tampered_archive(tmp_path: Path) -> None:
    archive, _ = build_release(tmp_path)
    with pytest.raises(ValueError, match="Archive does not match"):
        stage(tmp_path, archive, "0" * 64)


def test_refuses_manifest_membership_mismatch(tmp_path: Path) -> None:
    archive, digest = build_release(tmp_path, manifest="member_names")
    with pytest.raises(ValueError, match="ZIP members differ from manifest"):
        stage(tmp_path, archive, digest)


def test_refuses_manifest_member_hash_mismatch(tmp_path: Path) -> None:
    archive, digest = build_release(tmp_path, manifest="member_hash")
    with pytest.raises(ValueError, match="ZIP member differs from manifest"):
        stage(tmp_path, archive, digest)


def test_refuses_occupied_output(tmp_path: Path) -> None:
    archive, digest = build_release(tmp_path)
    (tmp_path / "output").mkdir()
    with pytest.raises(FileExistsError):
        stage(tmp_path, archive, digest)


@pytest.mark.parametrize("target_exists", [False, True])
def test_refuses_symlinked_output(tmp_path: Path, *, target_exists: bool) -> None:
    archive, digest = build_release(tmp_path)
    target = tmp_path / "target"
    if target_exists:
        target.mkdir()
    (tmp_path / "output").symlink_to(target)
    with pytest.raises(FileExistsError):
        stage(tmp_path, archive, digest)
    assert not any(path.name.startswith("tmp") for path in tmp_path.iterdir())


def test_refuses_unresolved_placeholder(tmp_path: Path) -> None:
    archive, digest = build_release(tmp_path, states_change="Unmatched {{MISSING}}.\n")
    with pytest.raises(ValueError, match="Ambiguous or missing published value"):
        stage(tmp_path, archive, digest)
