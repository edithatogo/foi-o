# NZ corpus-first frontier qualification — prospective plan

Status: planned, not executed. Maintainer direction 2026-12-04; baseline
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
  permission, rights or lawful processing; the Viewer inventory request was
  rate-limited. Do not fetch or expose private contents in public CI.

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
- [ ] Reuse existing optional local MAX/inference adapter boundaries, with
  task-specific model contracts; start from Python/lexical/regex/native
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
