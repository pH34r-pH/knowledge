# Knowledge architecture and first use

**Which parts of an nGPT claim can I reuse?** The [corpus article](../corpus/ml-techniques/complex-phase-aware-hyperspherical-transformers.md#a-hypersphere-changes-both-representation-and-update) describes a model design and reports a training result. The first accepted claim in the registry covers only which vectors the authors say they normalize. You can check that distinction in a browser, then inspect the evidence offline.

## Follow one citation

Find the paper through the [article index](../README.md#corpus) or run `git grep -il nGPT -- corpus/ml-techniques` in a clone. Open the article on complex, phase-aware and hyperspherical Transformers.

1. Find reference **7** in the article. It points to arXiv `2410.01131v2`. The [citation audit](../corpus/CITATION-AUDIT-2026-09-02-complex-phase-hyperspherical.md) records the article review. The [ledger](../corpus/LEDGER.md#2026-11-27--reconcile-three-pinned-arxiv-revisions) tracks later revision checks.
2. Look up `2410.01131` in [works.jsonl](../references/external/works.jsonl). The paper has a stable Work ID, `KWRK-000001`. Match that ID to `work_id` in [claims.jsonl](../references/external/claims.jsonl). Read the proposition and scope note for `KCLM-000001` together.
3. Find that Claim ID in the `claim_id` field of [evidence.jsonl](../references/external/evidence.jsonl). Record `KEVD-000001` locates the supporting words in the abstract and records the audit checks. Compare them with the [retained paper](../arxiv/2410.01131.pdf).
4. Look up the Work ID in [source-reviews.jsonl](../governance/source-reviews.jsonl). That row names the reviewed revision, file digest, review window and permitted uses. Here the permissions cover bibliographic metadata for indexing and search.

The evidence supports attributing the unit-norm design to the authors. Explaining **why** the reported training result occurred would require evidence isolating the effect of normalization.

## How the records fit together

```mermaid
flowchart TD
    Article["Corpus article"] -->|cites by identifier| Work["Work"]
    Claim["Claim"] -->|work_id| Work
    Evidence["Evidence"] -->|claim_id| Claim
    Review["Source review"] -->|work_id| Work
    Review -->|checks digest| Source["Retained PDF or metadata"]
    Work --> Report["Offline claim report"]
    Claim --> Report
    Evidence --> Report
    Review --> Report
```

The first arrows show how to look up records. The final arrows show inputs to the report. The [adapter](../tools/validate_external_claim_adapter.py) checks registry integrity. The [report](../tools/claim_review_report.py) selects accepted claims and uses [source admission](../tools/source_admission.py) to evaluate the recorded review on a given date. An article can cite a work without every sentence having a Claim ID.

## Check the example locally

Use Git and Python 3.12 from the repository root. Keep the retained source files in the checkout. These commands need no service, network access or extra Python packages.

```sh
python tools/validate_external_claim_adapter.py --root .
python tools/claim_review_report.py --commit "$(git rev-parse HEAD)" --as-of 2026-11-27 --claim KCLM-000001
```

The first command should print `OK: external claim adapter integrity valid`. The second prints JSON. At example revision `780390d7d9a5296b742ed55edba7d855a5348820`, look for these fields in `claims[0]`.

| Field | Expected value | What to check |
| --- | --- | --- |
| `work.source_review.state` | `verified` | The retained source passes the checks for this date. |
| `evidence[0].current_offline_support` | `true` | The accepted evidence still supports this attribution. |
| `review_reasons` | `[]` | The selected record has no flagged review gaps. |
| `empirical_applicability` | `not-assessed` | Any application to a model needs a separate evaluation. |

The report reads registry bytes from the exact local commit and checks retained files in the checkout. `--as-of` selects a review date within that snapshot. It cannot reconstruct earlier registry contents or establish live availability. Save `commit`, `registry_sha256` and `as_of` with the result.

## Diagnose an expired review

For the example revision, change the date to `2026-12-27` and add `--require-current`. The recorded window ends on December 26. The command still prints the historical claim, while `review_reasons` includes `source-expired`, `permitted_uses` is empty and the process exits 1. A later reviewed revision can give different results. Inspect the selected review row before reusing the source.

Exit 2 indicates an input or validation error. For `expected the full Knowledge commit`, supply the 40-character output of `git rev-parse HEAD`. For a digest mismatch, compare the pinned revision and the independently recorded digest before proceeding.

## When the version matches but the file changes

On December 12, 2026, the [source check](https://github.com/pH34r-pH/knowledge/actions/runs/48937445429)
observed two different PDFs for [Hyper-SET, revision 3](https://arxiv.org/abs/2502.11646v3).
The [article citation](../corpus/ml-techniques/complex-phase-aware-hyperspherical-transformers.md)
and `KWRK-000310` both specify that revision. The version string alone
cannot establish byte identity.

| PDF | SHA-256 |
| --- | --- |
| [Retained copy](../arxiv/2502.11646.pdf) | `eec03a89a07a1586cb050c84ad0edf78c244d25b87e69c2183c6199a6a98975f` |
| [Publisher copy](https://arxiv.org/pdf/2502.11646v3) observed that day | `7d628cf2300590b591247684eaa9a7ece7ec6b56b2afd4e4386cbb95b5a92d54` |

Both copies have 31 pages. Layout-preserving text extraction differed on
pages 5, 21 and 29. Keep the [original review](https://github.com/pH34r-pH/knowledge/blob/780390d7d9a5296b742ed55edba7d855a5348820/governance/source-reviews.jsonl#L22)
with the retained copy. Treat equivalence of the two files as unverified.

For **bibliographic indexing and search only**, a separate check of the
[publisher's Atom record](https://export.arxiv.org/api/query?id_list=2502.11646&max_results=1)
matched the title, ordered authors, original publication date, venue and
exact revision against the registered Work. The
[metadata snapshot](../governance/source-evidence/KWRK-000310.json)
is the input to the [schema v2 review](../governance/source-reviews.jsonl).
The use limits and expiry are unchanged. Any full-text use or claim
attribution requires its own evidence.

## Where to go next

- [BUILDING.md](../BUILDING.md#public-research-identity-maintenance) describes the review procedure. [The reference guide](../references/AGENTS.md#reviewed-source-metadata) covers live checks and revision coverage.
- The [documentation workflow](../.github/workflows/documentation-quality.yml) uses a pinned version of [Specified Development](https://github.com/pH34r-pH/specified-development) to check the feature layout and two onboarding records. The [adapter mapping](../onboarding.json) is accepted. The [claim review mapping](../onboarding-claim-review.json) is a candidate. Those tools are only needed for the specification checks.
- [Research Notes, milestone 007](https://github.com/pH34r-pH/research-notes/blob/main/articles/007-derive-before-training.md) cites the same nGPT paper as background. Its local derivative argument is a separate mathematical question. The offline commands above read only this repository.
- The [qualification contract](fleet-source-contract.md) explains how a downstream consumer checks the exact revision and workflow result. The adapter check covers the registries. Each additional article or report needs its own evidence.
