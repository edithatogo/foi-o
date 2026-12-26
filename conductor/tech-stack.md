# Technology Stack

## Languages and Runtimes

- Python 3.14 is the only supported control-plane runtime (`requires-python = ">=3.14"`; CI tests 3.14.5).
- Mojo/MAX is a frozen experimental compiled kernel/runtime layer; proposed Python-first simplification in [the Ponytail review](../docs/10-mojo-max-strategy.md). No new Mojo investment pending measured end-to-end benefit.
- RDF/Turtle, JSON-LD, JSON Schema, YAML, Mermaid, and Markdown are used for semantic contracts, fixtures, mappings, diagrams, and documentation.

## Python Package and CLI

- Build backend: Hatchling.
- Package layout: `src/foi_o_nz`.
- CLI entry points: `foi-o-nz` and `foionz`, implemented with Typer and Rich.
- Core runtime libraries include Pydantic, pydantic-settings, jsonschema, PyYAML, RDFLib, Loguru, meteorjson, and msgspec.
- JSON uses the directly imported, security-patched `meteorjson` fork while preserving existing serialized bytes and content hashes. Its upstream support ends on 2027-05-31; a separately versioned long-term encoder migration is required before then. The standard-library fallback remains available when the optional native wheel is unavailable. No `orjson` import hook or compatibility extra is installed.

## Optional Python Capabilities

- Analytics: Polars, PyArrow, DuckDB, LanceDB, and Narwhals.
- MCP: FastMCP.
- RDF validation: pySHACL.
- MAX/OpenAI experiments: OpenAI client and local/future MAX integration.
- Experiments: Instructor, Outlines, DSPy, LiteLLM, and OpenTelemetry API.

## Mojo/MAX Layer

- Mojo package lives under `mojo/foi_o_nz`.
- Mojo tests live under `mojo/tests`.
- Pixi manages Mojo/MAX environment tasks and Python editable installation.
- Mojo kernels currently cover deterministic state, clock, text, retrieval, guardrail, hash, redaction, transition, and epistemic helpers.

## Quality Tooling

- Test runner: pytest with pytest-xdist for the normal four-worker local/CI
  profile and a retained serial scheduled/release profile.
- Property-based testing: Hypothesis, with `default` (100 examples) and `fast`
  (10 examples) profiles selected via `HYPOTHESIS_PROFILE` (see
  `tests/conftest.py`); property tests cover retry-backoff invariants,
  state-machine transition legality, and checkpoint content-addressing.
- Trial tooling (radar-tracked, opt-in only): pytest-memray memory budgets
  (`make test-memray`) and pytest-gremlins scoped mutation testing
  (`make gremlins-trial`); neither gates normal CI runs.
- Coverage: coverage.py via pytest-cov, with an 80% configured threshold and a
  monotonic coverage ratchet (`.coverage-baseline.json`).
- Lint and format: Ruff.
- Type checking: ty for rapid feedback and BasedPyright with the tracked
  no-regression baseline plus a staged strict-mode ratchet over repaired runtime
  modules for the final static gate. Narrow exclusions preserve
  authorization-pinned executable governance files. Static analysis complements
  rather than replaces behavioral tests.
- Security and supply-chain tooling: zizmor, pip-audit, CycloneDX.
- Dependency robustness: Renovate lockfile maintenance (weekly, AI SDKs grouped);
  scheduled dependency-head (`uv lock --upgrade`) and dependency-floor
  (`uv lock --resolution lowest-direct`) fast-suite jobs in
  `.github/workflows/dependency-validation.yml`; pixi/uv environment parity gate
  (`make env-parity`, `scripts/check_env_parity.py`); monotonic coverage
  ratchet (`make coverage-ratchet`, baseline in `.coverage-baseline.json`).
- Adapter-boundary policy: AI SDKs (`openai`, `litellm`, `instructor`, `fastmcp`)
  may only be imported inside their designated adapter modules, enforced by the
  ruff `TID251` banned-api rule. Upstream SDK major-version churn stays
  isolated to a single file.

## Source Archive Migration

- `edithatogo/fyi-archive` was described as succeeded by `edithatogo/fyi-cli`,
  but GitHub reports it is not archived (2026-12-04). Resolve command/schema
  ownership and cutover evidence under #195 before retiring either surface.
  `fyi-cli` (Rust workspace: `fyi-cli`, `fyi-core`, `fyi-mcp`) performs
  multi-jurisdiction FOI capture against Alaveteli platforms.
- Historical evidence, manifests, and provenance records that reference
  `edithatogo/fyi-archive` remain valid as historical records and must not be
  rewritten. New cross-repo dependencies and coordination entries point to
  `edithatogo/fyi-cli`.
- Hugging Face repositories `edithatogo/fyi-archive-nz` (public repository) and
  the separately inventoried private evidence repository are the starting
  corpus inventory targets, not proof of completeness or permission to process.
  See the [NZ corpus-first plan](./tracks/remaining_evidence_and_release_gates_20260803/nz-corpus-batch-plan.md).
- TOML formatting/checking: taplo.
- Spelling/typos: typos.

## Common Commands

```bash
uv sync --extra dev --extra analytics --extra max --extra mcp --extra rdf --extra experiments
make test-fast
make test-full
make test-serial
uv run ruff check src tests scripts
uv run ruff format --check src tests scripts
uv run ty check
pixi install
pixi run py-quality
pixi run py-test
pixi run mojo-format-check
pixi run mojo-test
pixi run mojo-build
pixi run quality
```

## Architecture

FOI-O NZ is a standalone Python package and CLI with schema-first contracts, semantic-web artifacts, deterministic data-processing utilities, and an experimental Mojo/MAX kernel layer. The Python control plane owns mature data engineering and integration surfaces; Mojo/MAX is used for bounded deterministic kernels and future acceleration. The repository is not a monorepo and does not host the FYI archive payload.
