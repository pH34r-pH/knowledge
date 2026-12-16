# Corpus Research Ledger

Ledger of every `populate-corpus` run — one entry per topic written to `corpus/`. Mirrors the discipline of the vault's own `research-log.md`: consult this **before** researching a topic. If it's covered and still fresh, skip it or scope a new run to the delta; if stale, say so and re-run rather than trust it silently.

Status legend: **current** (trustworthy as-is) · **stale** (the field may have moved, re-check before reuse) · **superseded by …** (a later entry replaced it) · **extended by …** (a later entry built on it).

---

## Citation integrity

All 119 citations across the 10 articles below were audited on 2026-07-01 against the [citation-integrity gate](../.claude/skills/populate-corpus/references/citation-integrity.md) — independent per-article auditors resolved every reference (URL / arXiv id / DOI) and verified claim support, with a second independent re-check on every flag. **Zero fabricated sources; 6 over-citation/misattribution problems found and fixed, 5 false alarms dismissed.** Full report: [CITATION-AUDIT-2026-07-01.md](CITATION-AUDIT-2026-07-01.md).

## Entries

### 2026-12-15 — Dynamic dictionary randomness

- **Status:** current scoped preprint intake, pending local proof replay
- **Method:** deep-research, pinned primary text and independent statement scope review
- **Sources:** 1 · **Confidence:** medium for an attributed preprint, not an independent proof certification
- **File:** [Randomness in dynamic dictionaries](adjacent-knowledge/dynamic-dictionary-randomness.md)
- **Citation audit:** v1 HTML resolved; a separate reader checked Theorems 1.1–1.3 and Appendix B. The authors' Lean report is distinct from a local replay.

### 2026-11-27 — Reconcile three pinned arXiv revisions

- **Status** Current citation revisions for four articles.
- **Method** Compare pinned and current primary sources. A separate verifier checked the benchmark figures and the experimental scope.
- **Files** [Reasoning models](ml-techniques/reasoning-models.md), [preference optimization](ml-techniques/preference-optimization.md), [structured outputs](ml-techniques/structured-outputs-constrained-decoding.md), and [complex attention](ml-techniques/complex-phase-aware-hyperspherical-transformers.md).
- **DeepSeek-R1-Zero** The AIME 2024 baseline was 15.6%. Version 1 reported 71.0% pass@1 with 86.7% at cons@64. Version 2 and Nature report 77.9% pass@1 and 86.7% at cons@16 in Fig. 1a. The general AIME benchmark protocol in the v2 appendix separately describes cons@64. The corpus attributes the consensus label to Fig. 1a. [arXiv v1, Table 2](https://arxiv.org/html/2501.12948v1#S2.T2) · [arXiv v2, Fig. 1](https://arxiv.org/html/2501.12948v2#S2.F1) · [arXiv v2, Appendix D.1](https://arxiv.org/html/2501.12948v2#A4.SS1) · [Nature](https://www.nature.com/articles/s41586-025-09422-z)
- **Schema-key wording** Version 3 updates the title and bounds the changes in accuracy to the tested models and tasks. GSM8K has stronger evidence than Math500. [arXiv v2](https://arxiv.org/abs/2604.14862v2) · [arXiv v3, §§4.2–4.5](https://arxiv.org/html/2604.14862v3#S4.SS2)
- **Phase-Coherent Transformer** Version 3 retains the complex cosine and sigmoid gate. The depth result applies to the reported ListOps sweep at depths 2, 4, 6, 10, 14, and 20. The small evaluation batch limits a depth-scaling claim. [arXiv v2](https://arxiv.org/abs/2605.10123v2) · [arXiv v3, §3.3.1](https://arxiv.org/html/2605.10123v3#S3.SS3.SSS1) · [arXiv v3, Table 7](https://arxiv.org/html/2605.10123v3#S4.T7)

### 2026-09-07 — Minimality background interfaces

- **Status:** current scoped external attribution
- **Method:** pre-resolved author sources; independent entailment and visual checks
- **Sources:** 2 accepted · **Confidence:** high within explicit scopes
- **File:** [audit](../references/external/minimality-import-audit-2026-09-07.json), KWRK-000024/25, KCLM-000025/26, KEVD-000025/26
- **Citation audit:** independent matching PDF hashes; finite real exact WFA scope and zero-function boundary; countable positive-support statistical specialization, with a.e. general-model caveat. Legacy lecture date remains unverified; no false Fall2023 assignment.
- **Excluded:** inaccessible MIT Dudley binary (HTTP429), broader claim not used. Same-family verifier, graphify unavailable, no private vault or full copyrighted PDF redistribution.

### 2026-09-07 — Conditional nonlinear CCA citation boundary

- **Status:** current scoped external attribution
- **Method:** pre-resolved primary proceedings, independent entailment and visual scope checks
- **Sources:** 1 · **Confidence:** high for source attribution; published-proof completeness not certified
- **File:** [audit](../references/external/multiview-cca-audit-2026-09-07.json), KWRK-000023 / KCLM-000024 / KEVD-000024
- **Citation audit:** matching 36-page primary PDF downloads, exact ten-word quote, Gaussian and spectral assumptions, full function-class/population conditions, canonical alignment and residual-noise boundary. Independent audit found abbreviated independent-coordinate handling in AppendixF Step2; retained explicitly.
- **Residual limits:** no noise-free semantic recovery, arbitrary-prior guarantee or trained-encoder result; same-family verification; graphify unavailable. No private vault or full copyrighted PDF redistributed.

### 2026-09-07 — Discrete self-information and Shannon entropy

- **Status:** current scoped external evidence
- **Method:** primary author course notes, visual proof and independent narrowed entailment checks
- **Sources:** 1 · **Confidence:** high for the countably point-supported identity
- **File:** [audit](../references/external/discrete-self-information-audit-2026-09-07.json), KWRK-000022 / KCLM-000023 / KEVD-000023
- **Citation audit:** live MIT author/version resolution, equal independent download hashes, printed p.24 direct nonnegative-term calculation, exact three-word quote. Independent verifier explicitly accepted infinite entropy without subtraction and the countable measurable support restriction.
- **Residual limits:** abstract non-point atoms, differential entropy and unrestricted chapter kernel assumptions are excluded. Same-family verification; graphify update . unavailable. The deterministic adapter and all five tests passed. No private vault consulted.

### 2026-09-07 — Conditional geometric product canonicity

- **Status:** current scoped external evidence
- **Method:** pre-resolved primary research, visual and independent entailment checks
- **Sources:** 1 · **Confidence:** high for the explicitly scoped classical restatement
- **File:** [audit](../references/external/derham-audit-2026-09-07.json), KWRK-000021 / KCLM-000022 / KEVD-000022
- **Citation audit:** live explicit arXiv version1, two matching downloads, pp.1-2 visually checked, fourteen-word exact normalized quote. Independent verifier accepted classical statement; rejected interpreting absence of its hypotheses as universal nonidentifiability.
- **Residual limits:** original de Rham proof remains imported; no semantic names/statistical factors inferred; same-family verification; graphify update . unavailable. Deterministic adapter validation and all five tests passed. No private vault consulted.

### 2026-09-07 — Finite set-cover decision boundary

- **Status:** current scoped external evidence
- **Method:** primary original scan, deterministic OCR, visual and independent entailment checks
- **Sources:** 1 · **Confidence:** high within explicit finite decision encodings
- **File:** [audit](../references/external/set-cover-audit-2026-09-07.json), KWRK-000020 / KCLM-000021 / KEVD-000021
- **Citation audit:** Crossref/publisher DOI metadata resolved; two downloads match the 10879201-byte hash; p.94 theorem/problem visually checked; nine-word quote matched by local OCR after whitespace normalization. Independent verifier accepted with explicit-universe and positive-k distinctions.
- **Residual limits:** no P!=NP proof, approximation hardness or universal sensor-selection claim; same-family verification; graphify update . unavailable; deterministic adapter and all five tests passed. No private vault consulted.

### 2026-09-07 — Scalar Gaussian capacity boundary

- **Status:** current scoped external evidence
- **Method:** primary author notes, rendered theorem and independent entailment verification
- **Sources:** 1 · **Confidence:** high within the explicit real stationary memoryless channel model
- **File:** [audit](../references/external/awgn-capacity-audit-2026-09-07.json), KWRK-000019 / KCLM-000020 / KEVD-000020
- **Citation audit:** MIT author/course identity resolved; two independent downloads, same 971719-byte SHA256; Definitions17.1-17.3 and Theorem17.5 visually inspected. Seven-word locating excerpt. Independent verifier refined the operational power constraint before acceptance.
- **Residual limits:** no fixed-error strong converse, expected-across-message operational claim, peak-amplitude substitution or bits/second conversion. Source block-noise sentence omits variance scale; scalar theorem retained. Same-family verification; graphify update . unavailable; deterministic adapter and five tests passed.
- **Vault cross-links:** none

### 2026-09-07 — Invariance of domain and continuous encoding

- **Status:** current scoped external evidence; semantic graph refresh unavailable
- **Method:** author-resolved source, rendered theorem inspection and independent entailment verification
- **Sources:** 1 · **Confidence:** high within the stated Euclidean open-domain scope
- **File:** [audit](../references/external/invariance-domain-audit-2026-09-07.json), KWRK-000018 / KCLM-000019 / KEVD-000019
- **Citation audit:** Theorem2B.3 printed p.172; two independent downloads/renderings, same SHA256. Author page confirms Cambridge 2002 publication and maintained electronic version. Copyright2001 and PDF metadata2022 are not edition dates.
- **Residual limits:** lower-dimension consequence needs nonempty source; no arbitrary subset or boundary-half-chart substitution. Cor2B4 is not imported and its omitted nonempty-source premise is recorded. Same-family verifier; `graphify update .` unavailable; deterministic adapter checks remain independent.
- **Vault cross-links:** none

### 2026-09-07 — Hyperbolic polar volume and dimensional growth boundary

- **Status:** current scoped external evidence; semantic graph refresh unavailable
- **Method:** resolved primary source, rendered formula inspection and independent entailment verification
- **Sources:** 1 · **Confidence:** high within the exact hyperbolic model
- **File:** [audit](../references/external/hyperbolic-volume-audit-2026-09-07.json), KWRK-000017 / KCLM-000018 / KEVD-000018
- **Citation audit:** live author-hosted publication and Crossref metadata; both readers independently obtained the same PDF hash. Printed p.644 gives geodesic polar metric/density. The p.638 curvature convention is scalar curvature. Publication April 1991, not the August 1990 received date.
- **Residual limits:** n>=2 is required for positive exponential growth; n=1 is linear. No variable-curvature comparison, packing/embedding existence or learning advantage. Same-family verifier; `graphify update .` unavailable, deterministic adapter checks remain independent.
- **Vault cross-links:** none

### 2026-09-07 — Principal angles and orthogonal-complement bookkeeping

- **Status:** current scoped external evidence; semantic graph refresh unavailable
- **Method:** primary resolved-source pool, rendered theorem inspection and independent entailment verification
- **Sources:** 1 · **Confidence:** high within finite-dimensional positive-definite scope
- **File:** [audit](../references/external/principal-angle-audit-2026-09-07.json), KWRK-000016 / KCLM-000017 / KEVD-000017
- **Citation audit:** DOI/title and explicit arXiv v3 verified; both readers independently obtained the same PDF hash. Theorems 2.7/2.9 support unequal dimensions, zero padding and rank-difference extra ones. Online/print metadata is kept distinct from an unresolved generated 2018 PDF footer.
- **Residual limits:** no oblique/indefinite/infinite-dimensional extension; empty-angle maximum needs convention. Same-family verifier. `graphify update .` unavailable; deterministic adapter/schema validation remains independent.
- **Vault cross-links:** none

### 2026-09-07 — Real Grassmann graph atlas and complement

- **Status:** current scoped source evidence; local semantic graph refresh unavailable
- **Method:** resolved source/version pool, primary-page inspection and independent entailment review
- **Sources:** 2 · **Confidence:** high within the exact real finite-dimensional scope
- **File:** [audit](../references/external/grassmann-source-audit-2026-09-07.json), KCLM/KEVD-000015..16; existing Lee work reused and KWRK-000015 added
- **Citation audit:** both live and independently supported; exact short excerpts visually checked. Lee proves chart overlaps, smoothness, finite coverage and separation; KMS explicitly states the positive-definite real complement diffeomorphism. The block coordinate expression is marked as notation translation.
- **Residual limits:** same-family verifier; no complex-holomorphic complement claim or full source redistribution. `graphify update .` remains unavailable, with adapter/schema tests independent.
- **Vault cross-links:** none

### 2026-09-07 — Regularity and globality of imported geometry

- **Status:** current scoped source evidence; local semantic graph refresh unavailable
- **Method:** source/version resolution, live primary rendering and separate entailment review; bounded external adapter extension
- **Sources:** 3 · **Confidence:** high within recorded hypotheses
- **File:** [audit](../references/external/regularity-import-audit-2026-09-07.json), KWRK/KCLM/KEVD-000012 through 000014
- **Citation audit:** 3/3 resolved, live, excerpt-checked and independently supported. A Lee draft is identified by its own version/date, without a published DOI. Nash 1956 supports C∞ induced Riemannian metrics. Lebl's author text gives the C1 star-shaped converse and exact closed-path global criterion.
- **Residual limits:** same-family verifier; Lee theorem is stated with attribution rather than reproved. The zero-dimensional qualification is retained despite its omission in the displayed draft theorem. No full copyrighted PDFs committed. `graphify update .` is unavailable; adapter validation remains independent.
- **Vault cross-links:** none

### 2026-09-07 — Scoped embedding, delay and finite projection evidence

- **Status:** current source evidence; local semantic graph refresh unavailable
- **Method:** primary retrieval, deterministic DOI/title/span/liveness verification and separate entailment review; external-claim adapter extension, not a new survey article
- **Sources:** 4 · **Confidence:** high for the recorded narrow statements
- **File:** [audit](../references/external/embedding-import-audit-2026-09-07.json), KWRK/KCLM/KEVD-000008 through 000011
- **Citation audit:** 4/4 resolved, live and independently supported. Whitney scan excerpts visually verified; Takens/JL excerpts matched normalized PDF extraction. Distinguish Whitney 1936 weak versus 1944 strong bounds, the positive-dimensional restriction and historical smoothness convention, Takens generic pairs, and finite Euclidean JL distortion.
- **Residual limits:** same-family independent verifier. No full PDFs committed. `graphify update .` is unavailable on this desktop; adapter/schema validation remains independent. No cloud extraction substituted.
- **Vault cross-links:** none; no personal vault accessed

### 2026-09-07 — Scoped formal-theory external adapter evidence

- **Status:** current source evidence; local semantic graph refresh unavailable
- **Method:** primary retrieval → deterministic resolution/span/liveness → independent entailment; bounded extension of the external-claim adapter, not a new survey article
- **Sources:** 6 · **Confidence:** high for stated narrow attribution
- **File:** [audit](../references/external/formal-import-audit-2026-09-07.json), KWRK/KCLM/KEVD-000002 through 000007
- **Citation audit:** 6/6 resolved; 6/6 primary sources live; 6/6 scoped propositions independently supported. DOI works passed Crossref HTTP 200/title matching. Short spans matched normalized PDF text, with Blackwell visually verified from its primary scan. Corrected provisional Pappas DOI; retained finite-alphabet, finite-parameter, bounded-family, restricted-cone and bipartite boundaries.
- **Residual limits:** independent verifier used the same model family. Full source PDFs remain local scratch; only permitted short excerpts and source hashes are committed. `graphify update .` could not run because the CLI is absent; no cloud disclosure route was substituted. Source adapter validation is independent of that optional local semantic index.
- **Vault cross-links:** none; no personal vault accessed

<!-- newest first. Template per run:

### YYYY-MM-DD — <topic>

- **Status:** current
- **Pillar:** design-patterns | ml-techniques | adjacent-knowledge
- **Method:** vault-adapt | deep-research | storm | deep-research + storm
- **Sources:** <count> · **Confidence:** high | medium | low
- **File:** [corpus/<pillar>/<slug>.md](<pillar>/<slug>.md)
- **Citation audit:** <refs resolved>/<total> resolved · <urls live>/<total> URLs live · entailment <pass note> (Step 5 gate)
- **Vault cross-links:** <links, or "none">
- **Builds on / supersedes:** — (or link to the prior entry)

-->

### 2026-09-02 — Vector-symbolic representations and algebra-aware neural processing

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research
- **Sources:** 5 · **Confidence:** medium
- **File:** [corpus/ml-techniques/vector-symbolic-algebra-aware-neural-processing.md](ml-techniques/vector-symbolic-algebra-aware-neural-processing.md)
- **Citation audit:** 5/5 resolved · 5/5 liveness checks passed (one live IEEE bot interstitial independently resolved by DOI/indexed abstract) · 39/39 citation-bearing claim groups independently entailed across 48 citation tokens; 0 unrelated, contradictory, or residual-overstatement findings after one verifier-required citation split ([audit](CITATION-AUDIT-2026-09-02-vector-symbolic.md))
- **Vault cross-links:** none (vault paths unavailable on this host; public literature synthesis only)
- **Builds on / supersedes:** extends [representation–architecture co-design](ml-techniques/representation-architecture-co-design-language-models.md) and [attention internals](ml-techniques/attention-transformers.md) with explicit binding, superposition, order, cleanup, and retrieval-capacity controls
- **Open question:** no provenance-backed source runs the full learned-dense versus HRR/FHRR state × generic versus algebra-aware operator factorial on one matched workload; Hrrformer's evidence remains long-sequence classification rather than autoregressive language modeling.

### 2026-09-02 — Complex, phase-aware, and hyperspherical Transformer computation

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research + storm
- **Sources:** 11 · **Confidence:** medium
- **File:** [corpus/ml-techniques/complex-phase-aware-hyperspherical-transformers.md](ml-techniques/complex-phase-aware-hyperspherical-transformers.md)
- **Citation audit:** 11/11 resolved · 11/11 exact versioned URLs live · 35/35 citation-bearing claim groups independently entailed across 76 citation tokens; 0 unrelated, contradictory, or residual-overstatement findings after two verifier-required corrections ([audit](CITATION-AUDIT-2026-09-02-complex-phase-hyperspherical.md))
- **Vault cross-links:** none (vault paths unavailable on this host; public literature synthesis only)
- **Builds on / supersedes:** extends [representation–architecture co-design](ml-techniques/representation-architecture-co-design-language-models.md), [attention internals](ml-techniques/attention-transformers.md), and [state-space models and linear attention](ml-techniques/state-space-models-linear-attention.md) by separating positional phase, complex computation, spherical constraints, and depth semantics
- **Open question:** no cited study runs one budget-matched factorial spanning real versus complex state, fixed versus selective rotation, free versus fixed radius, and untied versus shared versus equilibrium depth; PCT's broadest evidence remains a recent single-author preprint.

### 2026-09-02 — Representation–architecture co-design for language models

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research + storm
- **Sources:** 8 · **Confidence:** medium
- **File:** [corpus/ml-techniques/representation-architecture-co-design-language-models.md](ml-techniques/representation-architecture-co-design-language-models.md)
- **Citation audit:** 8/8 resolved · 8/8 exact versioned URLs live · 19/19 citation-bearing claim groups independently entailed; 0 unrelated, contradictory, or residual-overstatement findings after six verifier-required corrections ([audit](CITATION-AUDIT-2026-09-02-representation-architecture.md))
- **Vault cross-links:** none (vault paths unavailable on this host; public literature synthesis only)
- **Builds on / supersedes:** extends [attention-transformers](ml-techniques/attention-transformers.md) with representation/operator interaction and causal-control design
- **Open question:** no cited study runs one shared, budget-matched representation × operator factorial across tokenization, geometric state constraints, and algebra-aware operators; the proposed crossed protocol remains a synthesis to be tested.

### 2026-09-02 — Logarithmic and closed numerical representations for neural arithmetic

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research
- **Sources:** 4 · **Confidence:** medium
- **File:** [corpus/ml-techniques/logarithmic-closed-numerical-representations.md](ml-techniques/logarithmic-closed-numerical-representations.md)
- **Citation audit:** 4/4 resolved · 4/4 URLs live or canonically resolved · full-text/primary-abstract claim spans independently re-checked; one CurveFP v2 internal percentage inconsistency bounded to its raw table values ([audit](CITATION-AUDIT-2026-09-02.md))
- **Vault cross-links:** none (public literature synthesis only)
- **Builds on / supersedes:** —
- **Open question:** whether closed-product savings survive memory, interconnect, scale transport, conversion, and realistic utilization in an independently reproduced accelerator.

### 2026-08-07 — Actor model versus CSP channels

- **Status:** current
- **Pillar:** design-patterns
- **Method:** storm
- **Sources:** 4 · **Confidence:** medium
- **File:** [corpus/design-patterns/actor-model-vs-csp.md](design-patterns/actor-model-vs-csp.md)
- **Citation audit:** 4/4 resolved · 4/4 URLs live · source pool independently retrieved with quote spans; recommendations limited to ownership, topology, and failure-model trade-offs
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** —

### 2026-08-07 — Structured concurrency

- **Status:** current
- **Pillar:** design-patterns
- **Method:** deep-research + storm
- **Sources:** 5 · **Confidence:** high
- **File:** [corpus/design-patterns/structured-concurrency.md](design-patterns/structured-concurrency.md)
- **Citation audit:** 5/5 resolved · 5/5 URLs live · source pool independently retrieved with quote spans; Java version claims pinned to cited JEPs
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** —

### 2026-08-07 — OpenTelemetry interoperability

- **Status:** current
- **Pillar:** adjacent-knowledge
- **Method:** deep-research
- **Sources:** 6 · **Confidence:** high
- **File:** [corpus/adjacent-knowledge/opentelemetry-interoperability.md](adjacent-knowledge/opentelemetry-interoperability.md)
- **Citation audit:** 6/6 resolved · 6/6 URLs live · source pool independently retrieved with quote spans; backend and storage claims deliberately excluded
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** —

### 2026-08-07 — Software supply-chain security

- **Status:** current
- **Pillar:** adjacent-knowledge
- **Method:** deep-research
- **Sources:** 6 · **Confidence:** high
- **File:** [corpus/adjacent-knowledge/software-supply-chain-security.md](adjacent-knowledge/software-supply-chain-security.md)
- **Citation audit:** 6/6 resolved · 6/6 URLs live · source pool independently retrieved with quote spans; inventory, provenance, and enforcement claims kept separate
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** —

### 2026-08-07 — Fine-tuning strategies

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research + storm
- **Sources:** 6 · **Confidence:** high
- **File:** [corpus/ml-techniques/fine-tuning-strategies.md](ml-techniques/fine-tuning-strategies.md)
- **Citation audit:** 6/6 resolved · 6/6 URLs live · source pool independently retrieved with quote spans; reported quality gains scoped to their evaluated setups
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** extends preference-optimization with parameter-surface and data-signal selection

### 2026-08-07 — Self-evolving agent systems

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** vault-adapt + deep-research
- **Sources:** 5 · **Confidence:** medium
- **File:** [corpus/ml-techniques/self-evolving-agent-systems.md](ml-techniques/self-evolving-agent-systems.md)
- **Citation audit:** 5/5 resolved · 5/5 URLs live · source pool independently retrieved with quote spans; preprint results marked benchmark-specific
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** —

### 2026-08-07 — Agent memory architectures

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research + storm
- **Sources:** 6 · **Confidence:** medium
- **File:** [corpus/ml-techniques/agent-memory-architectures.md](ml-techniques/agent-memory-architectures.md)
- **Citation audit:** 6/6 resolved · 6/6 URLs live · source pool independently retrieved with quote spans; “memory” mechanisms kept as distinct architectural categories
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** —

### 2026-08-07 — State-space models and linear attention

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research + storm
- **Sources:** 7 · **Confidence:** medium
- **File:** [corpus/ml-techniques/state-space-models-linear-attention.md](ml-techniques/state-space-models-linear-attention.md)
- **Citation audit:** 7/7 resolved · 7/7 URLs live · source pool independently retrieved with quote spans; architecture categories and benchmark claims kept qualified
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** extends attention-transformers with long-sequence alternatives

### 2026-08-07 — Mixture-of-Experts routing

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research
- **Sources:** 6 · **Confidence:** high
- **File:** [corpus/ml-techniques/mixture-of-experts-routing.md](ml-techniques/mixture-of-experts-routing.md)
- **Citation audit:** 6/6 resolved · 6/6 URLs live · source pool independently retrieved with quote spans; total parameters, active computation, and serving cost distinguished
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** —

### 2026-08-07 — Structured outputs and constrained decoding

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research
- **Sources:** 3 · **Confidence:** high
- **File:** [corpus/ml-techniques/structured-outputs-constrained-decoding.md](ml-techniques/structured-outputs-constrained-decoding.md)
- **Citation audit:** 3/3 resolved via arXiv metadata · 3/3 URLs live · entailment checked against the fetched abstracts; claims are limited to syntax constraints, the practitioner study, and the schema-key experiment
- **Vault cross-links:** none (protocol path unavailable on this host)
- **Builds on / supersedes:** —
- **Open question:** how much grammar-constrained decoding latency varies by grammar complexity and serving runtime; the cited guided-generation result does not establish a universal cost bound.

### 2026-07-02 — Reasoning / test-time-compute models

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** storm (3 perspectives: test-time-compute proponent / cost-generality skeptic / deployment practitioner)
- **Sources:** 22 · **Confidence:** high
- **File:** [corpus/ml-techniques/reasoning-models.md](ml-techniques/reasoning-models.md)
- **Citation audit:** 22/22 resolved · 20/22 directly fetchable (2 bot-blocked, confirmed real via search/mirror) · gate fixed 1 real misattribution (a rebuttal URL pointing at a *different* rebuttal — re-pointed to Opus & Lawsen arXiv:2506.09250), softened an overstated tracker annotation, corrected "Anthropic-led" to Anthropic Fellows program, pinned the R1 citation to v1 so its 71.0% figure stays checkable
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** whether the overthinking/inverse-scaling failure modes are a fixable reward-design problem or structural — the field is not settled; the collapse-vs-measurement-artifact dispute (Apple vs the rebuttals) is live.

### 2026-07-02 — Preference optimization: RLHF vs DPO vs GRPO

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research + storm (first dual-harness reconcile: mechanism from deep-research, DPO-vs-PPO contradiction map from STORM)
- **Sources:** 13 · **Confidence:** high
- **File:** [corpus/ml-techniques/preference-optimization.md](ml-techniques/preference-optimization.md)
- **Citation audit:** 13/13 resolved · 13/13 live · every load-bearing number checked against source full text · gate fixed 1 author misattribution (Yan et al., not Feng), 1 paraphrase-in-quotation-marks (replaced with the verbatim sentence), and an unsourced "16–64 samples" lower bound
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** the DPO-vs-PPO gap itself — the re-runs favoring PPO lean on math/code evals where PPO's edge is biggest, and much of the disagreement traces to eval-suite and length-normalization choices rather than the optimizer.

### 2026-07-01 — Prompt injection and the lethal trifecta

- **Status:** current
- **Pillar:** adjacent-knowledge
- **Method:** deep-research
- **Sources:** 7 · **Confidence:** high
- **File:** [corpus/adjacent-knowledge/prompt-injection-lethal-trifecta.md](adjacent-knowledge/prompt-injection-lethal-trifecta.md)
- **Citation audit:** 7/7 resolved · 7/7 live · entailment clean (all verbatim quotes confirmed in-source; no circular sourcing)
- **Vault cross-links:** none (complements the llm-pentest-sop's runtime-enforcement rule)
- **Builds on / supersedes:** —
- **Open question:** whether CaMeL-style capability/taint runtimes can become ergonomic enough for real adoption — the AgentDojo utility figures and developer-authored policies are early evidence.

### 2026-07-01 — LLM inference optimization: continuous batching, paged KV-cache, speculative decoding

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research
- **Sources:** 12 · **Confidence:** high
- **File:** [corpus/ml-techniques/llm-inference-optimization.md](ml-techniques/llm-inference-optimization.md)
- **Citation audit:** 12/12 unique resolved · all live (1 via bot-block workaround, USENIX) · gate cut an unsupported ~175% mis-tuning figure (traced to an uncited single-config Medium post) and merged a duplicate source entry
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** the continuous-batching-vs-speculative-decoding architectural tension (high batch for throughput vs low batch for latency) — MagicDec-style resolutions unverified; exact PagedAttention gather overhead unquantified from a primary source.

### 2026-07-01 — Durable execution engines (Temporal, Restate, DBOS)

- **Status:** current
- **Pillar:** design-patterns
- **Method:** deep-research
- **Sources:** 13 · **Confidence:** high
- **File:** [corpus/design-patterns/durable-execution-engines.md](design-patterns/durable-execution-engines.md)
- **Citation audit:** 13/13 resolved · 13/13 live · all load-bearing numbers verified verbatim; gate fixed 1 over-attribution (saga-gap framing recast as explicit synthesis) and 2 paraphrased titles
- **Vault cross-links:** none
- **Builds on / supersedes:** answers the open question in [saga-pattern](design-patterns/saga-pattern.md) (where the durable layer under a saga lives)
- **Open question:** vendor-reported performance figures (Restate ~94K steps/s; DBOS ~25x vs Step Functions) have no independent reproduction; DBOS's exactly-once semantics for non-Postgres external calls not pinned from a single primary source.

### 2026-07-01 — Model Context Protocol (MCP): the agent–tool integration standard

- **Status:** current
- **Pillar:** adjacent-knowledge
- **Method:** deep-research
- **Sources:** 9 · **Confidence:** high
- **File:** [corpus/adjacent-knowledge/model-context-protocol.md](adjacent-knowledge/model-context-protocol.md)
- **Citation audit:** 9/9 resolved · 9/9 live · gate fixed 3 entailment problems (spec-version relabel; Willison "lethal trifecta" attribution corrected to his June-2025 post, added as a source; N×M arithmetic de-cited to the framing source's actual claim)
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** how much of the self-reported adoption (10,000+ public servers, 97M+ monthly SDK downloads) reflects production use rather than experimentation — figures are Anthropic's own, no independent audit located.

### 2026-07-01 — Evaluating agents and models rigorously (baselines, significance, honest reporting)

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** vault-adapt (generalized from `~/brain/wiki/concepts/agent-evaluation-methodology.md`; extended with public reproducibility/leakage literature + this repo's local Claw-Eval / Terminal-Bench / OneMillion-Bench papers)
- **Sources:** 13 · **Confidence:** high
- **File:** [corpus/ml-techniques/agent-evaluation-methodology.md](ml-techniques/agent-evaluation-methodology.md)
- **Vault cross-links:** wiki/concepts/agent-evaluation-methodology.md (internal provenance)
- **Builds on / supersedes:** —
- **Open question:** no source gives a cost/benefit rule for how much eval rigor a decision justifies — when a cheap single-outcome check beats expensive trajectory-aware Pass^k grading with a human-calibrated judge is left to the reader.

### 2026-07-01 — System design fundamentals: load balancing, caching, sharding, consistent hashing

- **Status:** current
- **Pillar:** adjacent-knowledge
- **Method:** deep-research
- **Sources:** 15 · **Confidence:** high (one figure — Facebook memcache 17k→1.3k qps — softened to medium; NSDI PDF 403'd, sourced via secondary summaries)
- **File:** [corpus/adjacent-knowledge/system-design-fundamentals.md](adjacent-knowledge/system-design-fundamentals.md)
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** rebalancing/data-streaming mechanics under consistent-hashing ring membership change (Dynamo/Cassandra operational cost) were not deep-dived and warrant a dedicated source.

### 2026-07-01 — RAG retrieval architectures: vector, graph, and hybrid

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** storm (3 perspectives: dense-vector proponent / GraphRAG proponent / hybrid-retrieval-quality pragmatist)
- **Sources:** 20 · **Confidence:** medium (genuinely contested; each camp's results hold only on the slice it measured)
- **File:** [corpus/ml-techniques/rag-retrieval-architectures.md](ml-techniques/rag-retrieval-architectures.md)
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** no cited result runs dense-hybrid+rerank, GraphRAG/LazyGraphRAG, and long-context+router on one held-out mixed workload, nor prices total cost of ownership (index freshness, re-embedding, permission filtering) on a live, mutating, permissioned corpus.

### 2026-07-01 — Attention and the Transformer architecture, internals

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research
- **Sources:** 12 · **Confidence:** high
- **File:** [corpus/ml-techniques/attention-transformers.md](ml-techniques/attention-transformers.md)
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** whether induction heads remain the dominant in-context-learning mechanism at frontier scale (causal only for small attention-only models), and how well the √d_k unit-variance assumption survives real trained weights.

### 2026-07-01 — Idempotency keys and exactly-once-effect APIs

- **Status:** current
- **Pillar:** design-patterns
- **Method:** deep-research
- **Sources:** 9 · **Confidence:** high
- **File:** [corpus/design-patterns/idempotency-keys.md](design-patterns/idempotency-keys.md)
- **Vault cross-links:** none
- **Builds on / supersedes:** — (tight cluster with saga-pattern and resilience-patterns)
- **Open question:** when mutations need fencing tokens on top of idempotency keys, and what the key should be derived from (client UUID vs content hash) to survive a client's own retries.

### 2026-07-01 — The Saga pattern for distributed transactions

- **Status:** current
- **Pillar:** design-patterns
- **Method:** deep-research
- **Sources:** 13 · **Confidence:** high
- **File:** [corpus/design-patterns/saga-pattern.md](design-patterns/saga-pattern.md)
- **Vault cross-links:** none
- **Builds on / supersedes:** — (relates to idempotency-keys and resilience-patterns)
- **Open question:** where the boundary sits between saga-level business recovery and the underlying durable-execution layer for technical failures, and how durable engines like Temporal blur it.

### 2026-07-01 — Backpropagation and automatic differentiation

- **Status:** current
- **Pillar:** ml-techniques
- **Method:** deep-research
- **Sources:** 8 · **Confidence:** high
- **File:** [corpus/ml-techniques/backpropagation-autodiff.md](ml-techniques/backpropagation-autodiff.md)
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** reverse-mode accumulation order under fp16/bf16 mixed precision — no retrieved source covers the numerical-stability interaction (vanishing/exploding gradients are a property of the composed Jacobian, not the AD algorithm).

### 2026-07-01 — CQRS and event sourcing

- **Status:** current
- **Pillar:** design-patterns
- **Method:** storm (3 perspectives: proponent / pragmatist-skeptic / production operator)
- **Sources:** 12 · **Confidence:** high
- **File:** [corpus/design-patterns/cqrs-event-sourcing.md](design-patterns/cqrs-event-sourcing.md)
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** no source gives a quantitative break-even (event volume, retention horizon, regulatory class, team size) for event sourcing over CRUD-plus-audit-table, nor costs it against temporal tables / CDC as the middle option.

### 2026-07-01 — Resilience patterns: circuit breaker, retry with jitter, timeout budgets

- **Status:** current
- **Pillar:** design-patterns
- **Method:** deep-research
- **Sources:** 11 · **Confidence:** high
- **File:** [corpus/design-patterns/resilience-patterns.md](design-patterns/resilience-patterns.md)
- **Vault cross-links:** none
- **Builds on / supersedes:** —
- **Open question:** the authoritative composition order (timeout/bulkhead/breaker/budgeted-retry) and whether it should differ for control-plane vs data-plane calls is settled by no single source; no published percentile-style derivation exists for breaker thresholds comparable to AWS's timeout rule.

### 2026-07-01 — Graceful degradation: ranked fallback chains

- **Status:** current
- **Pillar:** adjacent-knowledge
- **Method:** vault-adapt (generalized from `~/brain/wiki/concepts/graceful-degradation.md`, corroborated with public sources)
- **Sources:** 6 · **Confidence:** high
- **File:** [corpus/adjacent-knowledge/graceful-degradation.md](adjacent-knowledge/graceful-degradation.md)
- **Vault cross-links:** wiki/concepts/graceful-degradation.md (internal provenance)
- **Builds on / supersedes:** —
- **Open question:** when a visible hard-fail is preferable to a silently-degraded answer — for money movement, safety, or auto-consumed output, a plausible-but-wrong last rung is more dangerous than an error, making "never hard-fail" an anti-pattern.
