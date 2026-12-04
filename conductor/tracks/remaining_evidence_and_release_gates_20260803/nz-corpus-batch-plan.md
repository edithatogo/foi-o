# NZ corpus-first frontier qualification — prospective plan

Status: NZ1 read-only inventory and repository-owned handoff preparation partially executed; source capture, complete reconciliation, rights authorization and qualified corpus upload remain blocked. NZ2–NZ5 not executed. Maintainer direction 2026-12-04; baseline
`2c49854530f510ee4440734a00f295b60776ec2f`. Implements the next work in
#26, #27, #82, #95, #195 and #81; engineering recovery #111–113/#75/#140.
Existing track and issue ownership remains canonical; do not create a parallel
programme. Use one scoped PR per implementation work package and stack only
true dependencies. Preserve earlier receipts and exact authorized bytes.

## Outcome and existing evidence

Replace the prospective one-case-at-a-time programme with a corpus census
and a frozen, rights-partitioned batch. All eligible data should have a
verified Hugging Face destination; all other data must remain accounted for
by safe metadata and an explicit exclusion/restricted-local disposition.
Do not upload raw restricted or unreviewed data, including to private cloud
storage. A private repository is an access control, not a reuse licence.

Read-only Hugging Face metadata observed 2026-12-04:
- Public `edithatogo/fyi-archive-nz`, revision
  `a4a99a76fa1059ef8512d216c98b4009912eb426`, reported repository size
  31,007,638 bytes.
- An existing private evidence repository was observed. Record its exact
  identifier, revision and size only in the restricted execution manifest.
- Previous verified July manifest contained 33,217 records with null licence
  fields. Those counts are historical, not current coverage. The observed
  repository metadata records do not establish document/attachment coverage,
  permission, rights or lawful processing. The Viewer and file-tree inventory
  succeeded on 2026-12-04; see NZ1 receipt below. Do not fetch or expose private
  contents in public CI.

## Sequenced implementation and acceptance

### NZ0 — Repair integration and reconcile (#111–113, #75, #140)
- [ ] Receive CI recovery PR #224 after exact hosted checks; qualify security
  fixes in existing bot PRs, resolve overlapping #218/#169 deliberately.
- [ ] Classify full-history privacy/secret results by safe path/rule/count;
  confirm true leaks, rotate credentials if needed, remediate without weakening
  gates. Distinguish scanner coverage gaps from privacy findings.
- [ ] Complete #112 shared Renovate migration only after healthy coverage;
  remove duplicate bot responsibility, retain lock/floor/head tests.
- [ ] Check actual track metadata, scope and GitHub issue status; distinguish
  repository-owned implementation from qualification and promotion. Preserve
  existing independent oracles and historical byte pins.
- [ ] Repair dictionary-input schema validation and validate exact annotation
  unit identity, ordering and byte pins before reliability calculation (trace
  all callers and respect pinned historical versions; negative regression
  tests first). Consolidate only proven duplicates; no new abstractions.

### NZ1 — Complete archive inventory and authorization (#82, #26, #195)
- [ ] Coordinate fyi-cli/fyi-archive actual owners and #195; inspect existing
  capture, manifest, attachment, delta, Hugging Face publication and recovery
  tools. Use existing CLI rather than a second uploader.
- [ ] Compare source inventories against exact public/private HF commits and
  remote file/shard hashes. Account for OIA and separately LGOIMA, request
  records, correspondence, attachments, source HTML, timestamps, provenance,
  authoritative legislation/versioned commencement and Gazette material,
  Ombudsman decisions, guidance and official aggregate reports. Record regime,
  source type, byte count, content digest, availability, duplicates, omissions,
  rights/PII risk and exclusions. No assumption that public availability
  confers redistribution rights.
- [ ] Freeze one source/policy snapshot with immutable manifest, policy and
  source terms hashes, item classification, storage destination, allowed
  capabilities (capture, storage, inference, evaluation, publication, training
  are separate), denial set and expiry. Apply `mappings/nz-source-rights-registry.yaml`;
  review class-level policy with the sole maintainer and necessary rights
  holders, retain record-specific exceptions. Unknown/restricted or
  disallowed destinations fail closed; metadata-only where permitted.
  Existing exact one/two-case approvals cannot be expanded retroactively.
- [ ] Submit one consolidated authorization packet for the permitted corpus
  partitions, destination and transformation contract. No per-document
  approval for items demonstrably covered by a valid batch policy. Exceptions
  alone require review; a materially new source, purpose, model provider,
  destination or rights policy requires new authorization.
- [ ] Use HF public repository for explicitly distributable metadata/derivatives;
  private repository for explicitly approved private storage only. Restricted
  local material remains local; safe opaque metadata accounts for omissions.
  Use chunked Parquet plus existing content-addressed artifact/manifest tools;
  immutable commit, per-shard digest, count, byte size and independent read-back
  receipt. Preserve raw bytes; never overwrite a reviewed snapshot. Verify
  destination visibility, ACL, retention and takedown before transfer.
- [ ] Acceptance: source = uploaded verified + retained locally + excluded +
  unresolved, disjoint counts at request and document grains; no unexplained
  omissions or mismatched digest; no content in GitHub logs/artifacts.
  An exact dataset revision and an independent receipt precede inference.
  Missing historical two-case bytes need not hold up the prospective census;
  historical conclusions remain limited.

#### NZ1 inventory receipt — 2026-12-04

Read-only evidence at the public HF revision stated above (file tree complete,
47 files, 31,007,638 bytes; Viewer complete, 33,217 request rows and 14 columns):

| Asset | Observed evidence | Disposition |
| --- | --- | --- |
| Request index | JSON 21,433,887 B, Parquet 3,921,208 B; generated card 2026-12-03, manifest SHA-256 `0823ad1214d60264770692d801eff8eba79ac109280616f91096ea0b3a0cd604` | Manifest digest corroborated by dataset provenance and card, not independently downloaded/rehashed in this review |
| Raw package | One package, 1 request, 2 events, 2 responses, 8 original files; attachments index empty, raw TAR 71,680 B | One bounded package, no archive-wide raw coverage |
| Private checkpoint evidence | Four ZIPs and one attributes file, complete tree enumerated; prior owner-side transfer and readback receipts | Retained discovery evidence, not document bodies or completed source population; exact private inventory stays restricted |
| Discovery | 150 pages, 150,000 CDX observations; pagination incomplete; resume key retained | Not unique request count; no production queue or cutover |
| Missingness | Card reports no non-null attachment, attribution, first-seen, last-updated or item licence fields; state mostly absent | Metadata-only; no inferred content coverage or rights |

Sources: [pinned dataset card](https://huggingface.co/datasets/edithatogo/fyi-archive-nz/blob/a4a99a76fa1059ef8512d216c98b4009912eb426/README.md),
[pinned provenance](https://huggingface.co/datasets/edithatogo/fyi-archive-nz/blob/a4a99a76fa1059ef8512d216c98b4009912eb426/dist/provenance.json),
[raw package manifest](https://huggingface.co/datasets/edithatogo/fyi-archive-nz/blob/a4a99a76fa1059ef8512d216c98b4009912eb426/raw-packages/nz-fyi/2026-09-11-34594859899/manifest.json),
[fyi-archive cutover plan](https://github.com/edithatogo/fyi-archive/blob/0e656465c39cc8d48accbb4746ec298d7329ad46/conductor/tracks/generic_instance_backfill_controller_20260812/plan.md)
and [#463](https://github.com/edithatogo/fyi-archive/pull/463).

**Owner reconciliation:** both source repositories remain active.
Capture: fyi-cli master `9dd711c5ee3f14d9b98ff665583c9aad5785d969`;
orchestration, preservation, publication: fyi-archive main
`0e656465c39cc8d48accbb4746ec298d7329ad46`. Its README and workflow
confirm the two-repo split. Cutover disabled, shadow parity incomplete.
[Upstream #465](https://github.com/edithatogo/fyi-archive/pull/465)
implements candidate hosted queue sealing and private readback using the
existing queue builder and mirror; commit `6caa6013588d848f04384a36f76f594ce90ef4f4` after typed-test remediation.
Hosted functional tests passed; strict typing requalification pending; no actual complete index or queue transfer has occurred.
Preserve the prior 150-page checkpoint; do not re-read verified pages.
The [source index workflow](https://github.com/edithatogo/fyi-archive/actions/workflows/nz_historical_source_indexes.yml)
is manually disabled and the earlier 61-page continuation allowance exhausted.

**Normative-source inventory:** use existing public HF repositories rather than
duplicate corpus uploads. Candidate pins (metadata only):
- [Current legislation](https://huggingface.co/datasets/edithatogo/corpus-legislation-nz)
  `092237323c434626f853328b9ffa35cc418d3c14`.
- [Historical legislation](https://huggingface.co/datasets/edithatogo/corpus-legislation-nz-historical)
  `d7ce1a6a4565f3f719c7acc929dca4fa005c7daf`.
- [DOI snapshot](https://huggingface.co/datasets/edithatogo/nz-legislation-corpus)
  `389ee079f209a65f1c68efc6adb1d95abd9ce3e4`; distinct preservation role.
Legislation main `ce5ed968f6beab9b82be96a8c9df4cac671b66fb` has official
NZ legislation and Gazette source registers; its NZ-OIA/NZ-LGOIMA audit
remains open. Reconcile OIA/LGOIMA effective versions, commencement,
Gazette, official guidance, Ombudsman decisions and PSC aggregate series
under legislation #105 and FOI-O #82; no verified completeness asserted.
Do not duplicate whole legal corpora into the FYI archive.
The normative inventories and rights, historical byte and attachment
availability, source coverage and population denominators remain unresolved.

#### NZ1 consolidated pending decision scope

This is a proposal, not an authorization or a completed frozen population.
Use one approval for bounded continuation from the 150-page checkpoint
(new total page cap, paced source access, no repeat reads), followed by
one immutable rights/storage/processing scope per eligible class. Record
the approved cap and policy hash before enabling any source-index dispatch;
do not re-enable the schedule. Use one pinned manifest and private queue
readback receipt; no production lease until exact completeness and parity
checks. Capture, private storage, local non-generative evaluation,
generative inference, public release and training are distinct permissions.
The current FYI dataset card explicitly states it is not published for model
training or generative-AI input. No LLM/OCR-model ingestion of authentic
content until the relevant use and provider/source rights are verified;
do not interpret generic public-interest research permission as model
permission. Official legislation, Gazette and guidance sources have
provider-specific exceptions; maintain separate eligibility and attribution.
The public/restricted inventories need not be downloaded to an operator's
computer; use the authorized existing hosted path with value-free receipts.
Unknown rights, disputed material, privacy risks, absent bytes, unresolved
archive-only slugs and missing source populations remain excluded/unresolved,
not silently treated as eligible.

- [x] Inspect both repositories, existing capture/archive interfaces and
  current public/private HF file trees; confirm current Viewer count and
  public manifest metadata.
- [x] Identify source checkpoint and disabled workflow; propose existing
  hosted handoff implementation in fyi-archive #465.
- [x] Record normative corpus candidate pins and open NZ legal-source audit.
- [ ] Receive and qualify #465; independent digest and complete queue receipt.
- [ ] Obtain explicit new source-read allowance and batch rights/storage/use
  scope; complete source inventory, classify every item and reconcile all
  request/document denominators, then verify permitted HF uploads.
- [ ] Record source/rights/receipt pins and exception accounting. Only then
  may NZ1 be completed and NZ2 authentic content inference proceed.

#### NZ1 operational reconciliation — 2026-12-04

Daily HF synchronization is active; [run 47151587940](https://github.com/edithatogo/fyi-archive/actions/runs/47151587940)
verified 33,217 records, zero materialised records, no added/updated/removed
rows, and the existing public manifest digest. The controller
[run 47285064146](https://github.com/edithatogo/fyi-archive/actions/runs/47285064146)
reported 33,244 captured records and zero pending batches. Its exact logs
show cap=0 (daytime), active workers=0, next_id=250001, and the incorrect
blocked_by_active_workers flag. This is a closed window, not a stale worker. The 27-record
difference is between counters, not a verified missing-ID list.
The monthly [publication run 46750506324](https://github.com/edithatogo/fyi-archive/actions/runs/46750506324)
failed before any publication: no retained merged manifests could be downloaded.
The index workflow remains disabled; no new source allowance or content-use
rights inferred. [Archive PR #467](https://github.com/edithatogo/fyi-archive/pull/467)
protects independent HF raw-package roots against destructive cleanup and
records the recovery lane in the existing archive track. It does not recover
missing bytes. Recover exact retained inputs or explicitly approved bounded
recapture; qualify durable delta/raw-package preservation before state advances.
Reconcile controller leases and exact request IDs; never release active work
or overwrite the public manifest using incomplete data.

#### Shared autonomous maintenance

- [FOI-O #226](https://github.com/edithatogo/foi-o/pull/226) and
  [archive #466](https://github.com/edithatogo/fyi-archive/pull/466) adopt
  the existing central, immutable read-only conflict observer from
  repository-standards revision `57e4a2ef8ed8b0739ab9070d64bc7a41a400a6f8`.
  Events are wakeups, native Git/structured proposals precede any agent work;
  retain bounded attempts, exact head/base checks, protected evidence and
  independent consumer verification. No remote writer, autonomous merge,
  model inference or new secret access.
- [FOI-O #227](https://github.com/edithatogo/foi-o/pull/227) proposes
  scheduled/manual-only Mojo qualification; preserve all routine Python
  controls and historical native evidence. Audit consumer interfaces and
  remove unnecessary runtime/dependency machinery only after qualification.
- [FOI-O #224](https://github.com/edithatogo/foi-o/pull/224) has a passing
  Python quality/test job on the repaired exact runtime. Supply-chain
  audit remains failing. Renovate #196 is not qualified: dependency sync
  failed on its latest inspected CI. Resolve compatible security pins
  without importing unqualified major updates or weakening audit gates.
- CareOps LAI #387/#402/#403 remains an upstream candidate for deterministic
  CI healing, bounded semantic escalation, local model role qualification
  and repeated-candidate detection. Do not duplicate its implementation
  or introduce unqualified writer/credential authority into FOI-O.
  Receive and independently qualify reusable components through the
  standards estate before opting into further capabilities.

All PRs remain receiving candidates until exact hosted checks and receiving
main verification. Neither successful scheduling nor a candidate PR implies
that data acquisition, repair, publication or a maintenance writer is active.

#### NZ1 incident chronology and next implementation receipts

- 2026-08-30: the archive's [raw retention incident](https://github.com/edithatogo/fyi-archive/blob/0e656465c39cc8d48accbb4746ec298d7329ad46/conductor/tracks/nz_hf_automation_recovery_20260830/raw-retention-review.md)
  recorded queue credit despite omitted raw objects. Subsequent retention
  was verified against temporary artifacts, not durable storage.
- 2026-09-01: [monthly publication succeeded](https://github.com/edithatogo/fyi-archive/actions/runs/33488701104).
  The public Hub history records one raw package deposited on 12 September.
  Later card refreshes are not evidence of source acquisition.
- 2026-10-01 and 2026-11-01: [October](https://github.com/edithatogo/fyi-archive/actions/runs/36848188458)
  and [November](https://github.com/edithatogo/fyi-archive/actions/runs/41298371645)
  monthly publication correctly refused 205 and 200 row partial replacements
  against the existing 33,217-row snapshot. December failed earlier on
  unavailable retained artifacts.
- [Archive #468](https://github.com/edithatogo/fyi-archive/pull/468)
  separates local mirror verification and actual source discovery, preserves
  source cursor, guards existing Hub identities, and reports the closed
  dispatch window separately from real worker capacity. No acquisition
  expansion. [Archive #467](https://github.com/edithatogo/fyi-archive/pull/467)
  now includes an offline additive candidate union in the existing manifest
  CLI; exact baseline retained, conflicting/cross-source/synthetic rows
  refused. It does not automatically publish or recover expired bytes.
- [fyi-cli #536](https://github.com/edithatogo/fyi-cli/pull/536) prioritizes
  the existing #309 source-boundary track, qualified Rust resource/CDX/replay
  and event receipt paths, and bounded discovery with explicit observations.
  The release-pinned legacy adapter remains until exact shadow parity.
- [repository-standards #278](https://github.com/edithatogo/repository-standards/pull/278)
  proposes an F07/F03 extension for outcome rather than job success,
  artifact expiry/readback, lease truth, cross-repo pin drift, coverage and
  deterministic repair. Reuse the central collector, not a second estate
  scanner; CareOps LAI remains unqualified.
- Receiving next: verify private sealed queue revision and bytes before
  acquiring a lease, bind the controller to the queue digest (not count
  alone), verify batch raw inventory and independent durable readback before
  credit. The current worker still reads a temporary GitHub artifact and
  uses a direct curl preflight; replace source-facing paths only with
  qualified fyi-cli commands. Never use a new source call just to prove a
  previously recorded result. Preserve the existing source scope/pacing,
  storage rights, and explicit cutover gate.

All changes are candidate PRs; checks, actual receiving main, complete source
discovery and durable corpus rights/coverage are still outstanding.

### NZ2 — Batch derivation and deterministic baselines (#26, #95)
- [ ] Run existing fyi-archive/foi-process/nlp-policy-nz integration on all
  eligible records, not sequential human approvals. Start with metadata-only
  census where allowed, then approved content shards in parallel. FOI-O owns
  semantics and verification; upstream projects own capture/OCR/extraction.
  Reuse `empirical_pipeline/`, provenance envelopes, extraction contract and
  CAS. No new orchestrator until demonstrated throughput/operability failure.
- [ ] Normalise HTML/email, embedded PDF text (MuPDF/Poppler), attachment
  MIME/page inventory and OCR fallback. Keep native text, page/region spans,
  source hashes and transformation provenance. Quarantine encrypted,
  malformed, unsupported, ambiguous or prompt-injected documents; never
  execute document instructions, code or tool calls.
- [ ] Produce immutable bronze source inventory, silver evidence-linked
  document/event candidates, gold *only for independently adjudicated*
  labels. A corpus-wide candidate output is not gold. Build OCEL and event
  time/interval estimates, observed/inferred/asserted/certified status,
  bitemporal legal source linkage, state/clock mappings, authority and
  uncertainty. Rule execution remains deterministic in rulespec-nz; no
  certification by models.
- [ ] Batch runner: deterministic shard IDs from input and transformation pins;
  bounded parallel workers, resumable content-addressed outputs, retry only
  failures, no duplicate outputs. Record included/excluded/unresolved counts
  per shard, code/model/tokenizer/weights/runtime/prompt/quantization/seed
  pins. Delta runs process changed artifacts only and preserve previous results.
  Independent verifier checks counts, hashes, source spans and authorization.
- [ ] Acceptance: complete eligible-cohort census, reproducible deterministic
  output, no cross-partition egress, restart/replay tests, negative gate tests.

### NZ3 — Local model qualification (no default heavy dependency)
- [ ] Reuse existing optional OpenAI-compatible/local inference adapter boundary;
  MAX is one candidate backend only, not a default requirement. With
  task-specific model contracts, start from Python/lexical/regex/native
  parsers, Legal-BERT previously pinned but not executed. Benchmark the
  following candidates on a stratified, rights-cleared development split;
  retrieve exact model cards and licenses, pin weights and runtime before use.
  Candidate listing is not an assertion of compatibility or performance.

| Task | Candidate baseline and challenger | Evaluate |
| --- | --- | --- |
| OCR/layout | Embedded text + Tesseract; Granite Docling 258M; Granite Docling V2 500M/2B; PaddleOCR-VL; MinerU2.5 | CER/WER, reading order, table structure, hallucinations, throughput |
| Span extraction / legal entailment | Rules + Legal-BERT; DeBERTa/modern encoder NER and NLI | Exact and overlap span F1; per-class error; abstention |
| Retrieval/reranking | BM25/lexical baseline; BGE/E5 embedding and cross-encoder reranker | Recall@k, nDCG, source/version retrieval |
| Document/case language model | Small instruction model (Qwen/Gemma/Granite family) and larger local challenger | Evidence-grounded typed outputs, unsupported assertion rate, cost |
| AI decision model | Logistic/boosted-tree baseline; small encoder classifier and calibrated selective router; process-state models | Brier, calibration, risk–coverage, rare-class recall, decision utility |
| Rule/code model | Local Qwen Coder or Granite Code candidate | Candidate tests/rule DSL translations, executable equivalence to independent oracle, security |
| Graph/time reasoning | Existing rule/state/Petri-net engines; constrained graph or temporal model only if incremental value shown | Legal time applicability, event order/interval accuracy, conformance |
| Privacy screening | Existing Presidio plus offline entity recognizer challenger | Recall on rare PII, reviewer workload, document-level false negatives |

Candidate model card references:
https://huggingface.co/ibm-granite/granite-docling-258M ;
https://huggingface.co/ibm-granite/granite-docling-v2-500m-mlx ;
https://huggingface.co/PaddlePaddle/PaddleOCR-VL .
Model choices beyond verified cards are screening candidates, not pinned
dependencies; check device, memory, license and supply chain. Run locally
with no source text in cloud APIs, external telemetry or public CI. Use
synthetic tests in GitHub Actions. Compare full precision and GGUF/MLX or
other quantized formats where supported; measure error and resource use
rather than assume quantization is harmless. Coding model generates proposed
tests/DSL only; deterministic independent checks and human legal review
remain necessary. No fine-tuning without separate explicit training rights.

### NZ4 — Frontier empirical qualification (#26, #27, #82)
- [ ] Preregister endpoints and split before evaluating: group by request,
  duplicate document/correspondence cluster, agency and time; held-out
  agencies and prospective/temporal split where support permits. Prevent
  duplicate/near-duplicate leakage; freeze unseen gold. Separate development,
  calibration, final test, and archive-wide inference. Rights-cleared
  independent expert annotation, dual labels, adjudication; model agreement
  is not human gold. Select stratified labels via precision/power calculation;
  oversample rare refusal/extension/transfer/review pathways and weight
  population estimates when justified. Preserve missingness and denominators.
- [ ] Compare deterministic baseline, small local task-specific model,
  larger local model, hybrid rule/model and ablations under identical
  observation budgets. Measure per-event/field F1, exact/span fidelity,
  OCR CER/WER, retrieval recall, event-time error/interval coverage,
  normative-rule correctness, process conformance false alarms, calibration
  and risk–coverage, cost/runtime/memory, uncertainty and group performance.
  Bootstrap at independent request/cluster level; confidence intervals,
  explicit unknowns, missingness sensitivity and locked evaluation outputs.
- [ ] Independently evaluate NZ legal clocks, exceptions and legal source
  versions; construct positive/negative/boundary cases from independent
  expert calculations rather than from implementation. Report observed
  deviations separately from actual legal non-compliance.
- [ ] Acceptance: prespecified thresholds, no false claims of certification,
  independent benchmark and complete reproducibility; report negative
  findings, failures and scope. Do not claim population coverage from a
  sample or benchmark.

### NZ5 — Beyond-frontier research, only after NZ4 (#81, #27)
- [ ] Bitemporal amendment-impact analysis: versioned legal sources and
  effective/observation dates, executable rule and ontology diffs, identify
  impacted historical cases/consumers without retroactive legal assumptions.
- [ ] Object-centric conformance across multiple requests, agencies,
  attachments and reviews; test observation-dependent deviations under
  missing-not-at-random sensitivity scenarios.
- [ ] Selective reasoning and value of information: calibrated abstention,
  decide which evidence or review resolves the largest expected error or
  uncertainty per unit of reviewer effort. Compare random/uncertainty
  sampling, selective routing and full observation in a replay experiment;
  no causal claims without identification assumptions.
- [ ] Transportability and equivalence/non-equivalence crosswalks using one
  contrasting regime after NZ qualification; never import legal rules
  without independent validation. Counterfactual policy simulation initially
  protocol only; no platform deployment or autonomous decision.
- [ ] Publish reproducible rights-cleared artifacts: HF dataset/model cards,
  versioned public benchmark where permitted, code/schema ontology release,
  executable experiment manifest, aggregate results, limitations and
  independent oracle; verify approved destination receipt. Registry #89–93
  and publication #74/#27 follow exact release scope, not automatically.

## Ownership and operating limits

FOI-O semantic authority and verification; fyi-cli/fyi-archive capture,
preservation and HF publishing ownership to be confirmed; foi-process/Mailweft
document/OCEL consumer evidence; nlp-policy-nz candidate extraction; legislation
official source packs; rulespec-nz deterministic legal rules; rac-conformance
programme evidence. Cross-repo PRs should use current pins, not the dated
workspace lock as live state. #95/#195 feedback uses existing provenance and
consumer contracts, not bespoke schema per case.

Human decision remains at the rights/purpose/destination scope, legal
certification and promotion boundaries. One immutable batch authorization
can cover repeatable processing of demonstrably eligible records; uncertainty,
privacy, new purposes or access conditions are exception gates. No upload,
analysis, training, disclosure or new publication authorization is implied by
this plan. No unrestricted corpus material in GitHub. Use deterministic tools
first and remove duplicate machinery only after caller and compatibility audit.

#### Scheduling and bound receiving — 2026-12-04

Retain the existing bulk live-source preference for 20:00–05:59
Pacific/Auckland (not a restriction on overnight processing and not an
operator prohibition established by this review). Existing cap, source
budget, rights and disabled monitor unchanged. Run all permitted stored-data
restoration, reconciliation, deterministic transformations, offline model
qualification, verification and maintenance independently of the source
window. Use local civil time and shared per-host pacing; 429/503, robots,
source authority and actual load take precedence over a desired schedule.
[Archive #469](https://github.com/edithatogo/fyi-archive/pull/469), stacked on
#465, adds an offline sealed-queue receiver and fresh queue-digest-bound
controller reservations. The controller CLI verifies the actual ZIP and
independent pins before generating a candidate lease; count equality alone
cannot establish identity. New bound completion refuses absent/mismatched
durable-readback fields. Receipt structure is not authentication; the
production worker still needs exact private HF retrieval, independent raw
readback and rights-qualified storage before credit or activation. Legacy
credits are not silently migrated. Continue to receive #465/#467/#468 before
retargeting #469; retain exact receiving-main evidence. No new source reads,
automatic publication or scope authorization inferred.

#### NZ1 bound worker receiving increment — 2026-12-04

[fyi-archive #470](https://github.com/edithatogo/fyi-archive/pull/470), stacked
on #469 and #465, now proposes a real-worker integration: exact private
queue readback and selected range before lease, existing fyi-cli capture,
original raw inventory plus selected identities and sidecars, private
content-addressed ZIP, exact Hub revision readback and reconstructed raw
inventory before controller completion. Raw source files and private logs
are not uploaded as public Actions artifacts; failed ranges retain a
sanitized marker and remain held for exact recovery. The owner-controlled
protected-environment scope must separately authorize the queue, source
budget and dedicated private raw destination, which must not be the index
checkpoint dataset. Source-only window, existing pacing and no-cutover
boundary retained. #465 review corrected malformed row exclusion and shell
failure handling; #467/#468 review and type/test fixes remain receiving
candidates. #470 latest checkpoint `f194de39cd905d6137a48e125ba128c27727175b`.
No source or raw data transfer, environment activation, new permissions or
completed NZ1 claim. Receive the stack in order onto actual main only after
exact hosted qualification; then complete the scope-specific hosted canary,
monitor migration, remaining source inventory and durable corpus coverage.
The queued offline AI security lane requests a dedicated labelled
self-hosted runner (archive run 47289458613); distinguish missing runner
availability from failed test evidence, retain the lane, and qualify its
actual execution rather than repeatedly requeue identical jobs.
