---
artifact: implementation-plan
revision: 1
acceptance: candidate-review
---

# Offline claim review implementation plan

## Implementation targets and direct path

CR-FR-001 uses Git object reads with replacement refs and lazy fetching
disabled. A regular blob at each required registry path supplies the
adapter's in-memory snapshot. A missing optional review file supplies the
same empty bytes as the existing fingerprint algorithm. Retained files in
the local checkout still need to match the digests in the pinned records.
For older revisions, use a local checkout containing their retained sources.
The fingerprint covers the committed registry bytes. A historical Windows
checkout converted to CRLF can yield a different working-file fingerprint.
The four registry files use LF on new checkouts.

CR-FR-002 sorts IDs and hashes each record as UTF-8 JSON with sorted keys,
compact separators and non-ASCII characters preserved. This matches
`domain_scaling_lab.research_knowledge_refs.canonical_record_sha256`.

CR-FR-003 indexes accepted supersession edges and groups evidence by claim.
Only accepted records with a fully passed audit and a retained support span
qualify as offline support. The historical acceptance rule is unchanged.

CR-FR-004 uses the existing offline source policy and copies only metadata
uses from a verified review. Indexing and search are independent decisions.
A matching digest adds no uses. No live source checker runs. The report has
no persistent state.

CR-FR-005 and CR-FR-006 reuse this review in memory. The writer supplies
one pair per cited span, using the evidence ID and canonical record digest
from the synthesis's pinned inputs. That record binds the claim, locator
when present, and support text digest. Resolve the exact evidence for
each accepted claim at the same commit. A different valid span for the
same claim cannot satisfy this dependency. Retain the individual reasons
and count each cited record requiring review once. Compare all fields
of an unaffected citation against its result before the source change.

## Public interface

```sh
python tools/claim_review_report.py --root "$KNOWLEDGE_CHECKOUT" \
  --commit "$PINNED_SHA" --as-of 2026-12-11
python tools/claim_review_report.py --root "$KNOWLEDGE_CHECKOUT" \
  --commit "$PINNED_SHA" --as-of 2026-12-11 --claim KCLM-000001 \
  --expected-content-sha256 "$CLAIM_SHA256" --require-current
```

The JSON report describes recorded inputs, including accepted historical
claims, the reason codes for gaps and any replacement IDs. A report exits
zero unless `--require-current` selects one exact claim that needs review,
in which case it exits one and still emits the report. An input or integrity
error exits two with no report. No switches, signatures or outputs of the
existing external claim adapter change.

For a synthesis, repeat `--require-support KEVD-ID SHA256` on one command
with the same root, commit and date. Use this mode separately from the
single-claim flags. It emits a compact support review with no free text
from the registry. It returns zero for a current set, one with a report
for review gaps and two without a report for unresolved references or
integrity errors. A current set is an offline review outcome. Permission
for a proposed use still requires its own decision.
