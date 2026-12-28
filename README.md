Structured research corpus for experiments with graph-based lookup and retrieval, automated research, and RAG pipelines

![Knowledge — Sources, evidence, and connections for research.](docs/assets/hero.png)

[**Architecture and first use**](docs/architecture-guide.md) walks one nGPT citation from the article to its evidence and shows how to check a claim offline.

[Repository map and validation](AGENTS.md) describes the source/evidence boundaries,
maintained Markdown navigation and exact local checks. Search the index, backlog
and corpus with `rg`; generated navigation graphs are no longer required.

[Fleet source qualification](docs/fleet-source-contract.md) records the exact-SHA offline adapter gate and its limited coverage.

**Continue building:** [BUILDING.md](BUILDING.md) — how to run the loop, the four research harnesses, and where all state lives.

[Long Haul research intake, 2026-12-28](references/external/long-haul-intake-2026-12-28.md) connects the public implementation and experiment backlog to 110 works, including six papers on memory and reasoning. The [source audit](references/external/long-haul-intake-audit-2026-12-28.json) distinguishes explicit references, named methods and selected citation trails.

**Research provenance:** [domain-scaling-lab literature audit (2026-09-01)](reports/domain-scaling-lab-literature-audit-2026-09-01.md) — the deduplicated, source-resolved bibliography behind the representation, receiver, geometry, modularity, training-dynamics, and numerical-representation research branches; [machine-readable JSON](reports/domain-scaling-lab-literature-audit-2026-09-01.json).

**Recurrent dynamics research (2026-10-09):** [Clark Lyapunov paper and 12 published/preprint predecessors](references/external/recurrent-dynamics-intake-2026-10-09.md) — numerical Lyapunov controls, task-preserving manifolds, recurrent-depth stability and latent-state handoff, with explicit evidence boundaries; [scoped identity audit](references/external/recurrent-dynamics-intake-audit-2026-10-09.json). Canonical Work identities: `KWRK-000175`–`KWRK-000187`.

**Second recurrent-dynamics literature pass (2026-10-09):** [stable non-normal transients, input-driven memory, fixed-point recall, loop-depth negative results, and CKA boundaries](references/external/recurrent-dynamics-second-pass-2026-10-09.md); [scoped source-identity audit](references/external/recurrent-dynamics-second-pass-audit-2026-10-09.json). Adds canonical Works `KWRK-000188`–`KWRK-000200`; no accepted claims or model replication.

## Citation integrity: how the corpus avoids hallucinated references

Every citation in this corpus passes a gate before it is committed, because a fabricated or misgrounded reference is worse than no article. Deterministic, un-gameable checks run first; model-based checks catch the rest. Full evidence base and guard list: [citation-integrity.md](.claude/skills/populate-corpus/references/citation-integrity.md).

- **Resolve every reference** *(deterministic)* — each DOI / arXiv id / URL is mechanically resolved (CrossRef, arXiv, OpenAlex); anything resolving to nothing, or to a *different* work than cited, is dropped. Fabrication is prompt-induced, so this is the highest-leverage guard.
- **Quote-span match** *(deterministic)* — the supporting text must actually appear in the fetched source; a plausible claim absent from the source is a misquote, however well it reads.
- **URL liveness** *(deterministic)* — every link must resolve live (or via the Wayback Machine); a `403` from a canonical host such as ACM or USENIX is treated as bot-blocking and re-checked via DOI, never called dead.
- **Entailment by a separate verifier** *(model-based)* — a checker that is **not** the writer, answering factored (without the draft in context), confirms each source genuinely supports its claim; this catches the "real source, wrong claim" misgrounding the deterministic layer can't.
- **Writer constrained to a verified pool** *(process)* — the writer may cite only sources the pipeline has already resolved, so fabrication is structurally impossible at write time rather than something to catch afterward.

First full audit (119 citations across all 10 articles, 2026-07-01): **zero fabricated sources**; 6 over-citation / misattribution issues found and fixed. Report: [corpus/CITATION-AUDIT-2026-07-01.md](corpus/CITATION-AUDIT-2026-07-01.md).

The [November citation audit](corpus/LEDGER.md#2026-11-27--reconcile-three-pinned-arxiv-revisions) records the changes across three arXiv revisions cited in four articles.

## Corpus

General-knowledge articles on software engineering design patterns, ML techniques, and adjacent high-value engineering knowledge — separate from the arXiv paper pipeline in `arxiv/`/`reports/`. Backlog: [TOPICS.md](TOPICS.md). Run ledger: [corpus/LEDGER.md](corpus/LEDGER.md). Protocol: [specs/001-corpus-population-loop/spec.md](specs/001-corpus-population-loop/spec.md), runnable as the `populate-corpus` skill.

**Design patterns**
- [Resilience patterns: circuit breaker, retry with jitter, timeout budgets](corpus/design-patterns/resilience-patterns.md) — three patterns that each cut a different link in the cascading-failure feedback loop, and how they compose.
- [Durable execution engines (Temporal, Restate, DBOS)](corpus/design-patterns/durable-execution-engines.md) — your program's execution state becomes a durable, crash-recoverable artifact; the log-plus-replay layer that absorbs the technical failures a saga can't.
- [The Saga pattern for distributed transactions](corpus/design-patterns/saga-pattern.md) — trade a distributed ACID transaction for local commits plus hand-written compensations, giving up Isolation.
- [Idempotency keys and exactly-once-effect APIs](corpus/design-patterns/idempotency-keys.md) — exactly-once delivery is impossible; at-least-once plus an idempotent receiver buys exactly-once effect.
- [CQRS and event sourcing](corpus/design-patterns/cqrs-event-sourcing.md) — event sourcing makes the log the source of truth; CQRS splits read from write; both are minority-case, bounded-context tools.
- [Structured concurrency](corpus/design-patterns/structured-concurrency.md) — a parent owns its child task lifetimes, making joins, failure, and cancellation an explicit scope policy.
- [Actor model versus CSP channels](corpus/design-patterns/actor-model-vs-csp.md) — choose mailbox-owned state or explicit flow topology from the failure and ownership model, not a universal speed claim.

**ML techniques**
- [Attention and the Transformer architecture, internals](corpus/ml-techniques/attention-transformers.md) — scaled dot-product attention as content-addressed averaging, why √d_k, and the n² cost behind FlashAttention, GQA, and RoPE.
- [Representation–architecture co-design for language models](corpus/ml-techniques/representation-architecture-co-design-language-models.md) — representation changes the operator's information and cost problem; crossed controls separate representation, operator, and interaction effects.
- [Complex, phase-aware, and hyperspherical Transformer computation](corpus/ml-techniques/complex-phase-aware-hyperspherical-transformers.md) — positional rotation, complex score maps, spherical state, and shared or implicit depth are separate axes that require matched controls.
- [Vector-symbolic representations and algebra-aware neural processing](corpus/ml-techniques/vector-symbolic-algebra-aware-neural-processing.md) — binding, bundling, order, similarity, and cleanup form one representation–operator contract; crossed controls separate VSA state from algebra-aware retrieval.
- [LLM inference optimization: continuous batching, paged KV-cache, speculative decoding](corpus/ml-techniques/llm-inference-optimization.md) — decode is memory-bandwidth-bound; two techniques recover the waste, the third trades compute for latency with a sharp failure mode.
- [Backpropagation and automatic differentiation](corpus/ml-techniques/backpropagation-autodiff.md) — AD is a third technique, not symbolic and not numeric; backprop is just reverse mode on a scalar loss.
- [RAG retrieval architectures: vector, graph, and hybrid](corpus/ml-techniques/rag-retrieval-architectures.md) — retrieval splits into semantic matching and scale; graph and hybrid are what you add when the dense core provably runs out of mechanism.
- [Preference optimization: RLHF vs DPO vs GRPO](corpus/ml-techniques/preference-optimization.md) — one axis: how much RL machinery you keep; route on the reward signal and data you actually have, not on which paper is newest.
- [Reasoning / test-time-compute models](corpus/ml-techniques/reasoning-models.md) — inference-time reasoning is a real, separate scaling axis, but the gains concentrate in verifiable domains and more thinking is not monotonically better.
- [Evaluating agents and models rigorously](corpus/ml-techniques/agent-evaluation-methodology.md) — the five-part discipline for not fooling yourself in evaluation, extended to agent-era trajectory grading and Pass^k reliability floors.
- [Structured outputs and constrained decoding](corpus/ml-techniques/structured-outputs-constrained-decoding.md) — constrained decoding guarantees a legal wire format, not a correct decision; schemas are both contracts and instruction channels.
- [Mixture-of-Experts routing](corpus/ml-techniques/mixture-of-experts-routing.md) — sparse experts trade active FLOPs for router, load-balance, placement, and tail-latency complexity.
- [State-space models and linear attention](corpus/ml-techniques/state-space-models-linear-attention.md) — long-sequence alternatives change the operator and state representation; linear asymptotics are not a universal speed claim.
- [Agent memory architectures](corpus/ml-techniques/agent-memory-architectures.md) — memory is a bounded retrieval-and-distillation system around fixed weights, not one undifferentiated store.
- [Self-evolving agent systems](corpus/ml-techniques/self-evolving-agent-systems.md) — useful adaptation is a guarded outer loop over versioned artifacts, with replay, promotion gates, and rollback.
- [Fine-tuning strategies](corpus/ml-techniques/fine-tuning-strategies.md) — choose the mutable parameter surface and learning signal separately: full updates, PEFT, and preference optimization solve different problems.
- [Logarithmic and closed numerical representations for neural arithmetic](corpus/ml-techniques/logarithmic-closed-numerical-representations.md) — logarithmic grids simplify product formation, but accumulation phases, finite-width closure, conversion, and system integration remain on the bill.

**Adjacent knowledge**
- [Graceful degradation: ranked fallback chains](corpus/adjacent-knowledge/graceful-degradation.md) — order methods best-to-worst, return on first success, own the last rung locally, never hard-fail.
- [Model Context Protocol (MCP): the agent–tool integration standard](corpus/adjacent-knowledge/model-context-protocol.md) — tool schema and execution move behind a runtime-discoverable wire protocol; N×M collapses to M+N, and every strength is the flip side of a documented attack.
- [Prompt injection and the lethal trifecta](corpus/adjacent-knowledge/prompt-injection-lethal-trifecta.md) — private data + untrusted content + an egress channel is exploitable in plain English; the only sound fix is deterministic enforcement in the runtime.
- [System design fundamentals: load balancing, caching, sharding, consistent hashing](corpus/adjacent-knowledge/system-design-fundamentals.md) — four scaling primitives that are one stack, all fighting naive hash-mod-N remapping under topology change.
- [Software supply-chain security](corpus/adjacent-knowledge/software-supply-chain-security.md) — inventory, provenance, and admission policy answer different artifact-trust questions and must compose.
- [OpenTelemetry](corpus/adjacent-knowledge/opentelemetry-interoperability.md) — a portable telemetry contract and pipeline, not a storage, query, alerting, or SLO backend.

<!-- one line per article, added by populate-corpus as the corpus grows -->

## Scoped formal-theory source records

The [2026-09-07 adapter audit](references/external/formal-import-audit-2026-09-07.json) pins six narrowly scoped sources for bisimulation, Myhill–Nerode, Blackwell comparison, spectral product growth, restricted lower-spectral algorithms, and bipartite operator Schmidt rank. These are attribution records, not new proofs or unrestricted imports.

The [embedding-source audit](references/external/embedding-import-audit-2026-09-07.json) adds four scoped records for the weak and strong Whitney bounds, Takens generic-pair delay embedding, and finite-set Johnson–Lindenstrauss distortion. Positive dimension, genericity and finite-domain limits remain explicit.

The [regularity audit](references/external/regularity-import-audit-2026-09-07.json) adds a correctly versioned smooth Whitney companion, intrinsic Nash isometry and C1 star-shaped Poincaré potential records.

The [Grassmann audit](references/external/grassmann-source-audit-2026-09-07.json) reuses the Lee manuscript for real smooth graph charts and adds the corrected KMS author copy for orthogonal-complement diffeomorphism.

The [principal-angle audit](references/external/principal-angle-audit-2026-09-07.json) pins the exact complement and projector-spectrum identities, including unequal-rank and zero-padding bookkeeping.

The [hyperbolic radial-volume audit](references/external/hyperbolic-volume-audit-2026-09-07.json) pins the geodesic polar formula, scalar/sectional curvature distinction and dimension-one boundary.

The [invariance-of-domain audit](references/external/invariance-domain-audit-2026-09-07.json) pins the exact continuous open-domain theorem and distinguishes the project dimension adapter.

The [Gaussian channel-capacity audit](references/external/awgn-capacity-audit-2026-09-07.json) pins the real per-use Shannon formula with explicit power/noise and operational boundaries.

The [set-cover complexity audit](references/external/set-cover-audit-2026-09-07.json) pins the finite decision theorem and its exact encoding/selection boundaries.

The [de Rham scope audit](references/external/derham-audit-2026-09-07.json) distinguishes conditional geometric canonicity from semantic identifiability.

The [discrete self-information audit](references/external/discrete-self-information-audit-2026-09-07.json) pins the KL/Shannon identification, including infinite entropy without subtraction.

The [nonlinear multi-view CCA scope audit](references/external/multiview-cca-audit-2026-09-07.json) separates a Gaussian/population/aligned-block result from arbitrary latent-factor identification.

[Minimality import scope audit](references/external/minimality-import-audit-2026-09-07.json): exact linear automata and discrete statistical sufficiency are distinct contracts.

## Claim-level recurrent-dynamics prior-art audit

The [2026-10-09 closure review](references/external/prior-art-closure-review-2026-10-09.md) connects the full 50-source review pool to its closest methodological predecessors and counterexamples. The [intake audit](references/external/prior-art-closure-audit-2026-10-09.json) maps 42 new identities and eight reused identities into the canonical Work registry, preserving all 200 prior records unchanged. Review depth and unresolved source limitations remain explicit; no independent replication, accepted scientific claim, or exhaustive-coverage assertion is made.
