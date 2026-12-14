# ontology registry and semantic quality

This track implements the live FOI-O global programme slice for **FOIO-REQ-ONT-001**. It preserves existing NZ evidence, uses immutable cross-repository references, and fails closed at human gates.

## SHACL assurance correction (2026-12-14)

The shared SHACL adapter and CLI require real constraint evaluation for default
success. An explicit parse-only mode retains the syntax utility and returns
unknown conformance. A missing validator must fail the strict check; both a
conforming graph and a parseable nonconforming graph require independent
positive/negative fixtures. No ontology, shape, legal-result or certification
semantics change. Existing RDF-enabled CI remains the hosted validation gate.
