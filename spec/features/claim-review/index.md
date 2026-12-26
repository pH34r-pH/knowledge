---
schema_version: 1
document_id: knowledge/claim-review
role: feature
feature_id: claim-review
revision: 1
target_status: mature-complete-product
approval_status: proposed
artifact_acceptance: candidate-review
delivery_status: designed-only
delivery_evidence: []
qualifiers: [living-spec-paradigm]
---

# Offline claim review

## Product description

A researcher can inspect the evidence and limitations of an accepted claim at an
exact Knowledge revision. The report keeps the historical attribution intact
and surfaces gaps that need review before reuse. It grants no publication,
training or empirical authority.

## Actors and acceptance scenarios

| Story | Actor and outcome | Independent acceptance scenarios |
| --- | --- | --- |
| CR-US1 | The Lab checks a pinned external claim. | AS1: The exact claim and its hash resolve without network access. AS2: A different claim hash fails even when the work is real. |
| CR-US2 | A maintainer inspects a proposed attribution. | AS1: Missing scope, stale sources and superseded evidence are visible. AS2: Metadata permissions cannot establish a mechanism or empirical applicability. |
| CR-US3 | A writer checks the exact support spans used in a synthesis. | AS1: A different current span cannot rescue a superseded citation. AS2: One missing, unconfirmed, changed, expired or retracted source flags the synthesis and leaves unrelated support unchanged. |

## Functional requirements

| ID | Requirement |
| --- | --- |
| CR-FR-001 | The report reads the four registry inputs at a supplied full local Git commit and records the existing registry fingerprint. It ignores working copies of the registries, refuses indirect or missing required inputs, applies adapter integrity checks, and makes no network requests. Historical absence of the optional review registry is explicit. |
| CR-FR-002 | The report lists accepted claims in ID order or resolves one exact accepted claim. It returns work, claim and evidence IDs with the Lab's canonical record digests. An unknown ID, a different expected claim digest or a request for a moving revision is an error. |
| CR-FR-003 | Each result exposes the proposition, recorded scope note, audit status, offline availability and accepted replacements. Missing scope, supersession or absence of current accepted, fully audited offline support requires review. The original claim and supporting record stay inspectable. |
| CR-FR-004 | The report evaluates the recorded source review at an explicit calendar date using retained local evidence. A missing, expired, superseded or otherwise unverified source requires review and grants no metadata uses. A verified work conveys only its approved metadata uses. Empirical applicability stays unassessed in every case. |
| CR-FR-005 | For a nonempty set of exact evidence IDs and record digests at the pinned commit, each dependency resolves to its own accepted claim and source review. A cited span needs review if the claim needs review or the named evidence lacks current audited offline support. Any gap makes the set require review. Missing, duplicate or mismatched references fail before a result is emitted. |
| CR-FR-006 | Dependency results contain identities, digests, review states and reason codes only. Claim prose, quotes, notes and source instructions cannot grant permissions or alter the checks. The result covers only the supplied citations and grants no authority to publish, train or augment a model. |

## Success criteria

| ID | Observable measure |
| --- | --- |
| CR-SC-001 | Every offline claim review case passes. Existing adapter validation, registry identities and source-report behavior remain unchanged. |

## Boundaries

An explicit date selects the source review window within the supplied
snapshot. It cannot reconstruct an earlier registry or establish live
availability. The reviewer still decides whether the stated limitations
cover the proposed use. A synthesis can omit a citation from its own input.
The check cannot establish the completeness of that list.
