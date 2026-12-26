"""SHACL validation helpers with optional pySHACL support."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from rdflib import Graph


def validate_with_shacl(
    data_graph: Path,
    shapes_graph: Path,
    *,
    data_format: str = "turtle",
    shapes_format: str = "turtle",
    parse_only: bool = False,
) -> dict[str, Any]:
    """Validate RDF data against SHACL shapes.

    By default, missing pySHACL fails the check. Set ``parse_only=True`` to
    check RDF syntax explicitly without evaluating constraints. ``ok`` reports
    success of the requested check; ``conforms`` is unknown (None) unless SHACL
    validation ran, and otherwise reports conformance to the supplied shapes.
    """
    data = Graph()
    data.parse(data_graph, format=data_format)
    shapes = Graph()
    shapes.parse(shapes_graph, format=shapes_format)
    if parse_only:
        return {
            "ok": True,
            "conforms": None,
            "mode": "parse_only",
            "data_triples": len(data),
            "shape_triples": len(shapes),
            "warning": "SHACL constraints were not evaluated (parse-only mode)",
        }
    try:
        from pyshacl import validate  # type: ignore[import-not-found]
    except ModuleNotFoundError:
        return {
            "ok": False,
            "conforms": None,
            "mode": "pyshacl_unavailable",
            "data_triples": len(data),
            "shape_triples": len(shapes),
            "warning": "pySHACL is unavailable; install it with uv sync --extra rdf",
        }
    conforms, report_graph, report_text = validate(
        data,
        shacl_graph=shapes,
        inference="rdfs",
        abort_on_first=False,
        allow_infos=True,
        allow_warnings=True,
    )
    return {
        "ok": bool(conforms),
        "conforms": bool(conforms),
        "mode": "pyshacl",
        "data_triples": len(data),
        "shape_triples": len(shapes),
        "report_triples": len(report_graph) if isinstance(report_graph, Graph) else 0,
        "report_text": report_text,
    }
