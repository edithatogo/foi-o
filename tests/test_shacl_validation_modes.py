from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest
from typer.testing import CliRunner

from foi_o_nz.cli import app
from foi_o_nz.shacl_validation import validate_with_shacl


@pytest.fixture
def nonconforming_graphs(tmp_path: Path) -> tuple[Path, Path]:
    data = tmp_path / "data.ttl"
    shapes = tmp_path / "shapes.ttl"
    data.write_text('<urn:subject> <urn:other> "present" .\n', encoding="utf-8")
    shapes.write_text(
        """@prefix sh: <http://www.w3.org/ns/shacl#> .
<urn:shape> a sh:NodeShape ; sh:targetNode <urn:subject> ;
    sh:property [ sh:path <urn:required> ; sh:minCount 1 ] .
""",
        encoding="utf-8",
    )
    return data, shapes


def test_parse_only_is_explicit_and_never_claims_conformance(
    nonconforming_graphs: tuple[Path, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    data, shapes = nonconforming_graphs
    assert validate_with_shacl(data, shapes)["ok"] is False
    monkeypatch.setitem(sys.modules, "pyshacl", None)

    result = validate_with_shacl(data, shapes, parse_only=True)

    assert result["ok"] is True
    assert result["mode"] == "parse_only"
    assert result["conforms"] is None
    assert "not evaluated" in result["warning"]


@pytest.mark.parametrize("parse_only", [False, True])
def test_cli_missing_validator_requires_explicit_parse_only(
    nonconforming_graphs: tuple[Path, Path],
    monkeypatch: pytest.MonkeyPatch,
    parse_only: bool,
) -> None:
    data, shapes = nonconforming_graphs
    monkeypatch.setitem(sys.modules, "pyshacl", None)
    args = ["validate-shacl", str(data), "--shapes", str(shapes)]
    if parse_only:
        args.append("--parse-only")

    result = CliRunner().invoke(app, args)

    assert result.exit_code == (0 if parse_only else 1), result.output
    payload = json.loads(result.stdout)
    assert payload["ok"] is parse_only
    assert payload["conforms"] is None
    assert payload["mode"] == ("parse_only" if parse_only else "pyshacl_unavailable")


def test_cli_reports_real_shacl_nonconformance(
    nonconforming_graphs: tuple[Path, Path],
) -> None:
    data, shapes = nonconforming_graphs

    result = CliRunner().invoke(app, ["validate-shacl", str(data), "--shapes", str(shapes)])

    assert result.exit_code == 1, result.output
    payload = json.loads(result.stdout)
    assert payload["mode"] == "pyshacl"
    assert payload["ok"] is False
    assert payload["conforms"] is False
