# testing scale and technology radar

This track implements the live FOI-O global programme slice for **FOIO-REQ-TEST-001**. It preserves existing NZ evidence, uses immutable cross-repository references, and fails closed at human gates.

## December 2026 JSON security follow-up

Remove the newly disclosed vulnerable `orjson` runtime from the existing security-lock candidate without changing historical evidence or serialization-dependent hashes. Qualify the directly imported `meteorjson` replacement against frozen legacy JSON, ledger, CAS, OCI, and lineage outputs before updating the real uv and Pixi locks. No import hook, compatibility extra, ignored advisory, or custom float serializer is permitted. The fork is temporary: complete a separately versioned long-term encoder migration before its announced support ends on 2027-05-31.
