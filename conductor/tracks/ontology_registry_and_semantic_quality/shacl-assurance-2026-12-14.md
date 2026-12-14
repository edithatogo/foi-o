# SHACL assurance correction

## Scope and decision

Track: `ontology_registry_and_semantic_quality`; requirement: FOIO-REQ-ONT-001;
linked issue: [#74](https://github.com/edithatogo/foi-o/issues/74); track project:
[FOI-O programme project 29](https://github.com/users/edithatogo/projects/29).
Related portfolio standard: [repository-standards #449](https://github.com/edithatogo/repository-standards/pull/449).

Reviewed baseline: `edithatogo/foi-o` main at
`2c49854530f510ee4440734a00f295b60776ec2f`, unarchived. The shared adapter previously
returned success for a parseable, nonconforming graph when optional pySHACL was
missing. The CLI consequently exited zero without checking constraints.

Strict SHACL is now the default for the existing API and command. A missing
validator returns `ok: false`, `mode: pyshacl_unavailable`, `conforms: null`;
the CLI exits 1. Explicit `parse_only=True` or `--parse-only` preserves the RDF
syntax utility, returns `mode: parse_only` and unknown conformance, and never
claims that SHACL ran. Real SHACL results expose Boolean conformance. Shape
semantics, RDFS inference settings and human-certification boundaries are unchanged.

All direct function callers were checked: the CLI and the two pre-existing
SHACL test modules. Command callers in README, Makefile and existing CI retain
strict behavior. The historical implementation report remains historical.

## Local verification

The focused regression was run against the original implementation first:
**6 failed, 6 passed**. Failures included the original CLI's false success when
pySHACL was missing and the absence of an explicit parse-only option.

After the correction:

```bash
.venv314/bin/python -m pytest -q tests/test_shacl_validation_modes.py tests/test_shacl_safety_profiles.py tests/test_schema_codegen_shacl.py --cov=foi_o_nz.shacl_validation --cov-report=term-missing
.venv314/bin/ruff check src/foi_o_nz/shacl_validation.py src/foi_o_nz/cli.py tests/test_shacl_validation_modes.py tests/test_shacl_safety_profiles.py tests/test_schema_codegen_shacl.py
.venv314/bin/ruff format --check src/foi_o_nz/shacl_validation.py src/foi_o_nz/cli.py tests/test_shacl_validation_modes.py tests/test_shacl_safety_profiles.py tests/test_schema_codegen_shacl.py
.venv314/bin/ty check --python .venv314/bin/python src/foi_o_nz/shacl_validation.py src/foi_o_nz/cli.py tests/test_shacl_validation_modes.py tests/test_shacl_safety_profiles.py tests/test_schema_codegen_shacl.py
```

Results: **12 tests passed**; the SHACL adapter has **100% statement/branch
coverage** in that run; focused Ruff lint/format and ty checks passed. Tests
include a real conforming graph, a real parseable nonconforming graph, missing
pySHACL, explicit syntax-only mode and CLI exit/JSON outcomes. Existing JSON
schema generation/drift tests also passed in this selection.

Runtime: CPython 3.14.5. Base and `rdf` dependencies were exported from the
baseline's frozen `uv.lock` and installed with hash verification in an isolated
environment; pySHACL 0.40.0, RDFLib 7.6.0 and Typer 0.26.8 were used. Test-tool
versions match the lock: pytest 9.1.1, pytest-cov 7.1.0, Ruff 0.15.21 and ty
0.0.59. This is a focused environment, not a full dev/analytics/MAX/MCP sync.
No dependency manifest or lockfile changed. The canonical lock SHA-256 is
`8b86c88c7dd37d3ff8ebe04b41bdec4b23738e2374fdf3cb1fdef5b17dbe50ec`.

## Review and remaining gates

An independent agent inspected the changed API, CLI and tests and found no
blocking semantic or compatibility issue. It confirmed that parse errors still
fail before either mode and a broken transitive pySHACL dependency also fails
closed. This was source review, separate from the executing agent's test run.
The `conductor-review` executable was not available; no execution of that
command is claimed.

Existing `.github/workflows/ci.yml` already installs the `rdf` extra, runs the
test suite and invokes strict `validate-shacl` in its smoke pipeline. The
corrective PR will use that hosted gate; no overlapping dependency/CI changes
from #224 or #229 are included. Full repository, Mojo/MAX and hosted validation
are not inferred from the focused local result. The PR remains unmerged.

For manual inspection, run the strict command against a graph missing a shape's
required property and observe exit 1 with `conforms: false`. Repeat with
`--parse-only` and observe syntax success with `conforms: null`. In an
environment without the `rdf` extra, the strict command must exit 1 with
`mode: pyshacl_unavailable`.
