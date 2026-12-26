# JSON security replacement qualification — 2026-12-14

## Decision

Replace the direct `orjson` dependency with `meteorjson>=3.13,<4`, resolved to 3.13.0, while retaining the existing `loads_json`/`dumps_json` signatures, native options, and missing-wheel standard-library fallback. Imports name the new module directly. The doctor command reports the new dependency. No import hook, compatibility extra, vulnerability exception, or custom JSON/float serializer is introduced.

This follows the [primary security disclosure](https://blog.trailofbits.com/2026/12/10/unpatched-critical-vulnerabilities-in-orjson/), which reports no patched upstream orjson release and recommends standard-library JSON or another suitable library, with meteorjson as a temporary compatibility option. The [upstream replacement documentation](https://github.com/trailofbits/meteorjson) promises the orjson 3.13 API and support through **2027-05-31**, not indefinite maintenance.

The existing 2026-12-07 receipt remains historical evidence. Its clean audit predates these disclosures. This follow-up qualifies a new candidate based on `560f08f2c5325f0559bb6659058416e878807acd`; it does not rewrite the prior receipt or approve a release.

## Why stdlib was not a drop-in change

The caller audit found serialization-dependent digests in ledger, CAS record/index/root, OCI manifest, lineage graph, diff, and agent/context-pack paths. The existing standard-library fallback is deterministic within its own behavior, but it is not byte-equivalent to the installed native path.

| Synthetic value | Existing native output | Existing stdlib fallback |
| --- | --- | --- |
| `{"a": 1}` | `{"a":1}` | `{"a": 1}` |
| `1e-5` | `0.00001` | `1e-05` |
| `1e-7` | `1e-7` | `1e-07` |
| Naïve datetime | ISO timestamp with `T` and `+00:00` | String with a space and no offset |
| Nonfinite float | JSON `null` | Nonstandard `NaN`/`Infinity` |

Compact separators alone do not resolve the float/date differences. The already-declared msgspec encoder also differed for positive exponents and UTC timestamps in a bounded comparison. Switching either into legacy ledger verification could reject previously valid records. A new serialization profile and explicit migration belong in a separate change.

The selected patched native library matches the frozen cases. No ledger algorithm, schema, historical digest, or public validation API is changed. The fallback remains exactly as before; this change does not claim that artifacts from the two existing backends have identical canonical bytes.

## Compatibility and security evidence

The new synthetic fixture `tests/fixtures/encoding_legacy_v1.json` was captured from the original candidate on CPython 3.14.5 with orjson 3.11.9. It contains ordinary controlled values, including Māori/Unicode text, exponent-bearing floats, negative zero, and a timestamp string. It is a test fixture, not corpus evidence.

New tests independently retain its bytes and hashes. They verify an old float-bearing ledger and detect a changed score; compare CAS record bytes, manifest/index roots, OCI manifest bytes and digests, and lineage identifiers; and preserve ordinary native and fallback read/write behavior. CAS and OCI raw blob digest checks hash stored bytes directly. They are distinguished from the ledger and manifest checks that reserialize data.

Additional scalar tests cover naïve/aware datetimes, a non-UTC offset, dates, Unicode/control characters, float exponents, negative zero, and nonfinite values. Invalid JSON/nonfinite tokens and invalid Unicode still raise JSON decode errors in the installed backend. A controlled regression reproduces the primary disclosure's distinct-key collision on the old parser and passes with the replacement.

Before replacement: **5 failed, 22 passed**, including the reproduced key-collision failure. On the final native lock: **70 passed** across eight encoding, ledger, CAS, lineage, OCI, context/retrieval, and related test modules; the encoding adapter has **100% statement and branch coverage**. Whole-tree Ruff lint/format, environment parity, and focused ty/BasedPyright checks pass. These checks qualify the exercised paths; ordinary hosted CI remains a separate receiving gate.

## Real lock regeneration and current audit

- uv **0.11.8**, matching CI: `uv lock --python 3.14.5 --upgrade-package pip`, followed by `uv sync --locked --python 3.14.5 --extra dev --extra analytics --extra max --extra mcp --extra rdf`.
- The uv lock retains format revision 3 and 185 package records. Relative to the previous candidate, only the direct project metadata, orjson-to-meteorjson replacement, and pip 26.1.2 to **26.3.1** change. The latter fixes the newly observed audit finding CVE-2026-13346; no advisory is ignored.
- Pixi **0.86.0**: `pixi lock --concurrent-solves 1 --concurrent-downloads 4`, followed by `pixi lock --check` with the same bounds. The genuine result changes the editable project's dependency metadata and replaces the two platform-specific orjson wheels with meteorjson wheels. Other package records are unchanged. The pre-existing Pixi pip 26.2.1 already satisfies that advisory's fix floor.
- The native environment imports meteorjson 3.13.0 and cannot import orjson. Current `pip-audit` exits 0: **161 external distributions audited, zero known vulnerabilities**. The unpublished first-party package is naturally unavailable on PyPI; there are no custom exclusions.
- Exact lock, native wheel, fixture, and audit identifiers are recorded in the accompanying machine-readable receipt.

## Retirement requirement

The track now records a separate long-term encoder migration, targeted for **2027-05-01** and required before upstream support ends on **2027-05-31**. That work must select a supported encoder, define/version its canonicalization contract, preserve raw-byte verification, and provide explicit legacy ledger compatibility or migration evidence. A deadline entry is not evidence that this later migration is complete.
