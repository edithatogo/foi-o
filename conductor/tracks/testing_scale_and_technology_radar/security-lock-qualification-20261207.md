# Security lock qualification candidate — 7 December 2026

Status: in progress, qualification-only. Do not merge this temporary workflow.
Refs #112, #224 and edithatogo/repository-standards#2. Parent exact #224 head `bf01671fa229e006a981acf280d127077e758b44`. Existing Python 3.14.5 Ubuntu 24.04 qualification passed; [actual security audit](https://github.com/edithatogo/foi-o/actions/runs/47285864857/job/144882254369) failed on 75 rows across 13 packages. Earlier locked sync drift and unavailable 26.04 runtime are observed failures, not hypothetical. Reuse the existing uv 0.11.8 and Python 3.14.5 pins. Local uv 0.10.0 is not the qualified toolchain and DNS cannot reach GitHub/registries; no local lock generation claimed.

## Scope and acceptance

- [~] Generate candidate using the native resolver with the named audit-supported floors, retaining existing compatible major lines where specified. Do not write or fabricate package hashes or regenerate every ecosystem lock indiscriminately.
- [ ] Verify candidate digest, compare lock changes to old graph, independently confirm audit and assess transitive changes; only a reviewed lock patch may be transferred to a separate implementation PR. This temporary qualification workflow must never be integrated.
- [ ] Retain Python/Rust/Mojo/governance/privacy/locked sync and full existing suite; review actual Pixi parity and optional experiments separately. No gates weakened, no data collection, clinical/legal acceptance or publication.
- [ ] Retain safe duplicate PR disposition after qualified receiving main, then reconcile #112 and #224.

Audit inputs: `authlib>=1.9.1,<2`, `certifi>=2026.10.18`, `dnspython>=2.9.2,<3`, `fastmcp>=3.4.10,<4`, `fastmcp-slim>=3.4.10,<4`, `filelock>=4.2.1,<5`, `joserfc>=1.7.6,<2`, `mcp>=1.30.0,<2`, `msgpack>=1.2.3,<2`, `opentelemetry-api>=1.45.2,<2`, `pyjwt>=2.15.0,<3`, `urllib3>=2.8.0,<3`, `virtualenv>=21.14.10,<22`, `zizmor>=1.28.0,<2`. Include fastmcp-slim as the coupled package; virtualenv 21.14.10 minimum reflects the highest observed fix in the prior audit. These are resolver targets, not assertions of availability or complete security. Run the actual installed-environment audit, fail closed on findings, installation failure or incompatibility. Retain only public lock/diff/source digests and audit JSON. No workspace-wide artifact, secrets or new write permissions. Candidate may fail and is not acceptance. Existing programme or release locks are not edited here. No publication.

```mermaid
flowchart TD
  A[Exact #224 candidate, audit floors and pinned runtime] --> B[Native uv lock resolution]
  B --> C{Lock resolved and manifests unchanged?}
  C -->|No| F[Retain available failure evidence; hold]
  C -->|Yes| D[Retain candidate lock and digest; locked sync]
  D --> E[Run pip-audit]
  E --> G[Retain audit and candidate artifact]
  G --> H{Audit passed?}
  H -->|No| F
  H -->|Yes| I[Review diff and qualify all normal gates in separate PR]
```

[BPMN 2.0 model](security-lock-qualification-20261207.bpmn). No automatic merge, updater, branch writer or provider change.
