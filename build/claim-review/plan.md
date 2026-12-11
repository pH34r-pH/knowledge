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
uses from a verified review. No live source checker runs. The report has
no persistent state.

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
