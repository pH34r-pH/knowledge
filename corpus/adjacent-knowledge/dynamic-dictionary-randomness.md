---
title: Randomness in dynamic dictionaries
pillar: adjacent-knowledge
method: deep-research
date: 2026-12-15
sources: 1
confidence: medium
---

# Randomness in dynamic dictionaries

## What it is

A dynamic membership dictionary answers whether a key is present while the key set changes. Yingchareonthawornchai and Žužić show that deterministic dictionaries cannot promise constant amortized probes for both insertion and lookup over all operation sequences in the linear-space regime of their model. At capacity $N$, with word and key width $w=2\lceil\log_2 N\rceil$, a deterministic structure using $O(N)$ cells encounters a sequence of at most $2N$ operations from empty that costs $\Omega(N\log\log\log N)$ probes. The theorem only needs insertions and membership queries, not deletion [1, Theorem 1.1].

## When to reach for it

Use this bound to reject a proposed universal guarantee if the design admits arbitrary online insertions, exact membership, deterministic state evolution, the specified word-width scaling, and linear space. Do not apply it unchanged to immutable manifests, workload distributions, dense IDs, or approximate membership. Check effective key-domain and machine-word assumptions rather than inferring a bound from a digest's advertised bit width [1, §§1.1–1.2].

## How it works

The cell-probe model charges memory reads and writes but lets computation be free. An adversary may inspect memory before choosing the next operation; it is not a claim about what a typical request trace does. The proof balances lookup depth against insertion writes. If every lookup uses at most a fixed $d$ probes, the authors force at least $N^{1+\varepsilon_d}$ cell changes along some insertion sequence of length at most $N$. The induction pins an early probe and replays the remaining behavior at lower depth. The paper extends the trade-off to amortized lookups before using it to derive the mixed-sequence bound [1, Theorems 1.2 and 6.1, §§3–6].

## Trade-offs

- **Immutable snapshot:** static perfect hashing is a different problem. The paper cites deterministic static construction with $O(N\log N)$ build time and constant worst-case lookup [1, §1].
- **Dense key range:** when $w\leq\log_2 N+O(\log\log N)$, packed indexing can use the smaller universe. The separate very-wide-word regime $w=N^{\Omega(1)}$ also admits a constant-amortized cell-probe construction; this is not a practical prescription for fixed-width hardware [1, Theorem 1.3 and Appendix A].
- **Randomized methods:** the cited expectations are not uniform guarantees against a party that can observe randomized internal state. Fixing a seed for experiment replay does not make a probabilistic guarantee hold for all adversarial sequences [1, §§1.1–1.2].
- **Verification scope:** Appendix B reports Lean checks for the main results and gives a statement-by-statement comparison. Some constants and proof routes differ; cell-probe upper bounds are not blanket word-RAM bounds. This entry does not claim independent kernel replay [1, Appendix B, Table 3].

## In practice

For a service with an immutable artifact manifest and mutable staging index, test the two paths separately. Compare deterministic snapshot lookup against build cost and memory; for live changes compare a seeded hash baseline against a deterministic tree with an explicit weaker bound. Log build/resize costs, memory per live key and p99 insert/lookup on representative and controlled stress traces. Drop the universal simultaneous constant-time target only when the model matches. Do not drop practical benchmarks or infer a finite-size crossover from a triple logarithm.

## Further reading

1. Sorrachai Yingchareonthawornchai and Goran Žužić, [Constant-Time Dynamic Dictionaries Need Randomness](https://arxiv.org/html/2612.15100v1), arXiv:2612.15100v1 (2026). Theorems 1.1–1.3, §§3–6 and Appendix B.
