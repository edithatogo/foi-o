# Mojo/MAX strategy

## 2026-12-04 Ponytail review — proposed change of direction

Treat Python and existing native libraries as the supported default; the
Mojo implementation should be frozen as an optional experiment pending
measured benefit. This is a proposed supersession of the historical
Mojo-first decision below, not deletion of prior evidence or interfaces.

Findings at main `2c498545`: `mojo/cli.mojo` emits a human-readable smoke demo
but `native_kernel.py` invokes `--json` and expects a JSON result. A native
build therefore does not demonstrate usable native conformance; the facade
computes Python fallback before calling the external binary. Existing local
benchmarks measure Python only; the stored readiness example records 27
operations, 29 cases and `ok_for_native_release: false`. Separate Mojo
format/test/build, Pixi lock and environment parity add maintenance without
an established end-to-end benefit. MAX's optional OpenAI-compatible client
can serve other local backends without any Mojo code.

Ponytail recommendation: no new Mojo kernels or native bridge work. Audit
consumer references and pinned release/fixture evidence, then move experimental
CI to manual/opt-in and remove unneeded mandatory Pixi/MAX setup from the normal
Python quality lane in a scoped PR; preserve historical sources, receipts,
certification invariants and public compatibility until migration qualifies.
Keep the portable endpoint adapter if needed. Reconsider compiled acceleration
only if a profiled corpus workload shows an actual hotspot, existing Polars,
DuckDB, PyArrow, standard library or existing Rust consumers cannot address it,
and a representative end-to-end benchmark demonstrates material net runtime or
cost benefit including startup/serialization and memory, with exact output and
independent-oracle parity. Suggested practical threshold: at least 20% end-to-end
wall-time or cost improvement, prespecified before the experiment. No new
technology merely to claim frontier status. No runtime changes made by this review.

## Historical scaffold decision

FOI-O NZ adopts a Mojo/MAX-first direction without pretending the Mojo data ecosystem is already a replacement for Polars/DuckDB.

## Decision

Use Mojo for:

- deterministic event/state kernels;
- certification-boundary predicates;
- future hot-loop NLP functions such as text normalisation, redaction-marker scanning, local tokenisation, and candidate-event scoring;
- future MAX-adjacent local inference/embedding experiments.

Use Python/Polars/DuckDB/LanceDB for:

- FYI manifest ingestion;
- JSONL/Parquet export;
- analytical summaries;
- vector indexing until a Mojo-native option is mature;
- RDF/SHACL/JSON Schema validation.

## Rationale

The first public value is not raw compute. It is a correct process contract: typed states, evidence, provenance, assertion status, reporting derivability, and human certification boundaries. Mojo should accelerate deterministic pieces once the semantics are stable.

## Stability labels

| Layer | Status | Notes |
| --- | --- | --- |
| Mojo stdlib and compiler tooling | First-party but moving | Keep code small and covered by CI. |
| MAX serving | First-party platform | Useful for future local extraction endpoints. |
| Polars/DuckDB | Production | Preferred for dataframes/querying now. |
| LanceDB | Useful optional extra | Suitable for future local embedding indexes. |
| MojoFrame and similar | Experimental | Track, but do not anchor v0.1 on it. |
