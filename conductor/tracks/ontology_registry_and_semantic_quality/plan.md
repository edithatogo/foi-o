# Plan

- [x] Re-audit live repository, siblings and GitHub.
- [x] Record requirements, risks, decisions and output ledger.
- [x] Implement the global namespace, registry ledger, and quality-control records.
- [x] Run review and closeout evidence.
- [x] Human gates authorized under `conductor/sole-maintainer-blanket-authorization-2026-08-30.json`.

## SHACL assurance correction (2026-12-14)

- [x] Make SHACL success require constraint validation; retain explicit parse-only API/CLI mode.
- [x] Verify missing-validator, conforming/nonconforming RDF and CLI exit-code examples; record runtime and hosted-check limits in `shacl-assurance-2026-12-14.md`.
- [x] Reconcile the corrective branch with the received security/runtime prerequisite from #229 and refresh the live inventory for its additional test module; see the 2026-12-15 integration section in `shacl-assurance-2026-12-14.md`.
- [ ] Observe the existing hosted RDF-enabled CI for the corrective PR.

Scope: existing Python/RDFLib/pySHACL adapter, linked issue #74. This correction
does not change shapes, ontology meaning, certification or legal conclusions.
