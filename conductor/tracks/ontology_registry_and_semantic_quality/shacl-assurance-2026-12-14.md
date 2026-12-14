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
are not inferred from the focused local result. At this initial 2026-12-14
qualification snapshot, the PR remained unmerged.

For manual inspection, run the strict command against a graph missing a shape's
required property and observe exit 1 with `conforms: false`. Repeat with
`--parse-only` and observe syntax success with `conforms: null`. In an
environment without the `rdf` extra, the strict command must exit 1 with
`mode: pyshacl_unavailable`.

## Receiving-base integration (2026-12-15)

The prerequisite [PR #229](https://github.com/edithatogo/foi-o/pull/229) was received
at `4f81d7c14caf49fb9d297dc4075747cec290105d` after its ordinary
[CI](https://github.com/edithatogo/foi-o/actions/runs/49313839006), programme and
privacy checks passed. The corrective branch was reconciled locally as a normal
two-parent merge of its existing head
`daa829249ecf79558420a0fa8410c2337e1b7ad7` and that actual receiving commit.
The shared CLI merged without conflict and retains the received meteorjson
dependency diagnostic alongside strict SHACL and explicit parse-only handling.

The initial runtime, lock hash and outcomes above remain historical evidence.
This integration check instead used CPython 3.14.5 with the received frozen
`dev`, `analytics`, `max`, `mcp` and `rdf` dependency environment. The inherited
uv lock SHA-256 is
`584da9114a6ac811efb68811e99d3b5d0f7048802113198930710a46033021b4`.

The three SHACL/schema test modules plus `tests/test_ontology_maturation_plan.py`
passed **22 tests**, with **100% statement and branch coverage** for the SHACL
adapter. Focused Ruff lint/format, ty and BasedPyright checks passed. The live
coverage-matrix and generated maturation example now count **201 Python test
modules**, including the new SHACL regression module; their drift assertions
are retained. RDFS inference and certification shapes retain their original
content. Exact-head hosted qualification of this corrective PR is a separate
receiving gate and was pending at this local integration snapshot.
