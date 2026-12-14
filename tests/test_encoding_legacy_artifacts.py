"""Check legacy bytes and stored hashes without an old serializer dependency."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from hashlib import sha256
from pathlib import Path
from typing import Any

import pytest

from foi_o_nz.cas import (
    build_cas_manifest,
    canonical_record_bytes,
    digest_file,
    materialise_jsonl_cas,
    read_cas_manifest,
)
from foi_o_nz.io import write_jsonl
from foi_o_nz.ledger import canonical_record_json, verify_ledger_jsonl
from foi_o_nz.lineage import build_lineage_graph
from foi_o_nz.oci_layout import materialise_oci_layout


@pytest.fixture
def legacy() -> dict[str, Any]:
    return json.loads((Path(__file__).parent / "fixtures/encoding_legacy_v1.json").read_text())


def test_canonical_record_bytes_match_frozen_legacy_hash_material(legacy: dict[str, Any]) -> None:
    assert canonical_record_json(legacy["record"]) == legacy["record_json"]
    assert canonical_record_bytes(legacy["record"]).hex() == legacy["record_bytes_hex"]


def test_existing_ledger_verifies_and_still_detects_tampering(
    tmp_path: Path, legacy: dict[str, Any]
) -> None:
    source, ledger = tmp_path / "records.jsonl", tmp_path / "ledger.jsonl"
    source.write_text(legacy["source_jsonl"], encoding="utf-8")
    ledger.write_text(legacy["ledger_jsonl"], encoding="utf-8")
    assert verify_ledger_jsonl(source, ledger, record_type="event")["ok"] is True
    record = {**legacy["record"], "score": 2e-5}
    write_jsonl(source, [record])
    assert verify_ledger_jsonl(source, ledger, record_type="event")["ok"] is False


def test_existing_cas_hashes_survive_without_reserializing_stored_files(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, legacy: dict[str, Any]
) -> None:
    monkeypatch.chdir(tmp_path)
    source = Path("records.jsonl")
    source.write_text(legacy["source_jsonl"], encoding="utf-8")
    manifest_path = Path("manifest.json")
    manifest_path.write_text(json.dumps(legacy["cas_manifest"]), encoding="utf-8")
    old_manifest = read_cas_manifest(manifest_path)
    assert digest_file(source)[0] == old_manifest.entries[0].sha256
    assert build_cas_manifest([source]).root_digest == old_manifest.root_digest
    result = materialise_jsonl_cas(source, Path("cas"), Path("cas-index.jsonl"))
    assert result["root_digest"] == legacy["materialised_cas"]["root_digest"]
    assert Path("cas-index.jsonl").read_text(encoding="utf-8") == legacy["cas_index_jsonl"]
    source.write_text(legacy["source_jsonl"] + " ", encoding="utf-8")
    assert digest_file(source)[0] != old_manifest.entries[0].sha256


def test_existing_oci_blob_digest_and_regenerated_manifest_match(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, legacy: dict[str, Any]
) -> None:
    class FixedDateTime(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 12, 14, tzinfo=UTC)

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr("foi_o_nz.oci_layout.datetime", FixedDateTime)
    source = Path("records.jsonl")
    source.write_text(legacy["source_jsonl"], encoding="utf-8")
    old_blob = legacy["oci_manifest_json"].encode("utf-8")
    assert sha256(old_blob).hexdigest() == legacy["oci_manifest_digest"]
    result = materialise_oci_layout([source], Path("oci"))
    assert result["manifest_digest"] == legacy["oci_manifest_digest"]
    manifest = Path("oci/blobs/sha256") / result["manifest_digest"]
    assert manifest.read_bytes() == old_blob
    assert digest_file(manifest)[0] == legacy["oci_manifest_digest"]
    assert Path("oci/index.json").read_text(encoding="utf-8") == legacy["oci_index_json"]


def test_existing_lineage_node_and_graph_identifiers_match(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, legacy: dict[str, Any]
) -> None:
    monkeypatch.chdir(tmp_path)
    source = Path("records.jsonl")
    source.write_text(legacy["source_jsonl"], encoding="utf-8")
    graph = build_lineage_graph([source])
    assert graph.graph_id == legacy["lineage"]["graph_id"]
    assert [node.model_dump(mode="json") for node in graph.nodes] == legacy["lineage"]["nodes"]
