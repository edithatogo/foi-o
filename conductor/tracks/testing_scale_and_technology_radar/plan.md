# Plan

- [x] Re-audit live repository, siblings and GitHub.
- [x] Record requirements, risks, decisions and output ledger.
- [x] Implement the requirements validator, reusable programme quality workflow, and technology radar.
- [x] Run review and closeout evidence.
- [x] Human gates authorized under `conductor/sole-maintainer-blanket-authorization-2026-08-30.json`.

## December 2026 JSON security follow-up

- [x] Capture old serializer and ledger/CAS/OCI/lineage byte and digest fixtures; show why stdlib is not a compatible replacement for existing hashes.
- [x] Replace the vulnerable direct dependency with qualified `meteorjson`; preserve both installed-runtime and explicit missing-wheel fallback behavior.
- [x] Regenerate uv/Pixi locks using their actual resolvers; prove no selected `orjson` distribution or import-hook compatibility extra remains.
- [x] Run native compatibility/security checks and current dependency audit; see `security-json-replacement-receipt-20261214.md` and its JSON receipt.
- [x] Refresh the live coverage-matrix and generated maturation inventory to 200 Python test modules after the new legacy-artifact test exposed two stale-count assertions in the first hosted run. Retain both assertions and all historical qualification receipts.
- [ ] Record hosted CI at the new candidate head.
- [ ] Complete a separately versioned long-term encoder migration by 2027-05-01, before upstream support ends on 2027-05-31.
