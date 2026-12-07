# Native security lock candidate receipt — 7 December 2026

Refs #112, #224, #228, edithatogo/repository-standards#2. This implementation candidate descends from the exact existing CI-repair head `bf01671fa229e006a981acf280d127077e758b44`; original #224 remains untouched. The qualification-only [#228](https://github.com/edithatogo/foi-o/pull/228) workflow, Mermaid and BPMN are retained on its separate branch, not integrated. [Native resolver and audit job](https://github.com/edithatogo/foi-o/actions/runs/47751765937/job/146405994508) passed. [Artifact](https://github.com/edithatogo/foi-o/actions/runs/47751765937/artifacts/16030078391) was independently downloaded, archive and internal checksums verified; reversing then reapplying the retained patch reproduced both exact input/output bytes. TOML graph comparison: 185 package records unchanged in number, zero added/removed names, 16 version changes, top-level metadata unchanged; dependency lists changed for python-discovery and virtualenv only. Review of package compatibility remains part of full CI.

The Git blob was reconstructed from the verified artifact against exact old lock (not fabricated metadata), independently SHA-1 checked before connector upload and returned exact expected object `0eb6c9a7aa4d207ed7ea97c2024c3e9415fdcb93`. Output SHA-256 `3c829d37bff05710d4f9825feb7bbd27210f09c7d5de1a21d91fcf28b1ba7c64`. No temporary writer or qualification workflow is present in this implementation branch.

| Package | Previous | Candidate |
|---|---|---|
| authlib | 1.7.2 | 1.9.11 |
| certifi | 2026.6.17 | 2026.11.20 |
| dnspython | 2.8.0 | 2.9.2 |
| fastmcp | 3.4.4 | 3.4.13 |
| fastmcp-slim | 3.4.4 | 3.4.13 |
| filelock | 3.29.7 | 4.3.3 |
| joserfc | 1.7.3 | 1.8.0 |
| mcp | 1.28.1 | 1.30.0 |
| msgpack | 1.2.1 | 1.2.4 |
| opentelemetry-api | 1.43.0 | 1.46.1 |
| packaging | 26.2 | 26.4 |
| pyjwt | 2.13.0 | 2.15.1 |
| python-discovery | 1.4.4 | 1.9.10 |
| urllib3 | 2.7.0 | 2.8.0 |
| virtualenv | 21.6.1 | 21.16.0 |
| zizmor | 1.27.0 | 1.33.1 |

Audit result: 162 dependency records, zero vulnerability rows; unpublished first-party foi-o-nz 0.8.1 skipped by pip-audit as not found on PyPI. Existing CI extras only, not all experiment or Pixi environments. Prior audit: 75 rows across 13 packages. The current lock must pass existing ordinary CI/security/coverage/privacy/governance gates, real Pixi parity and applicable release-boundary review. Do not close #224 or any duplicate bot security PR until actual receiving commit and dependency equivalence verified. No release, data acquisition, empirical analysis or publication. [Machine receipt](security-lock-candidate-receipt-20261207.json).
