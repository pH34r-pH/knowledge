---
artifact: independent-test-contract
revision: 1
acceptance: candidate-review
---

# Offline claim review independent test contract

Run `python tools/test_claim_review_report.py`. Each case uses disposable
local Git objects and independent expected values.

| Case | Requirements | Stimulus | Expected observable result |
| --- | --- | --- | --- |
| CR-001 | CR-FR-001, CR-SC-001 | Change a working registry, use a moving revision, remove required inputs or commit an invalid record. Block network calls. | Only the named commit supplies the registry. Missing and invalid inputs fail before output. An older snapshot with no review file remains readable. |
| CR-002 | CR-FR-002, CR-SC-001 | Look up a claim with Unicode text. Substitute the hash for another record or select a missing claim. | Valid IDs resolve to independently computed canonical hashes. A wrong ID or hash fails with no report. |
| CR-003 | CR-FR-003, CR-SC-001 | Supersede accepted evidence and claims. Omit a scope note and try passing only audited metadata. | The old records and explicit replacements remain visible. Missing scope and unavailable offline evidence block the single-claim check. |
| CR-004 | CR-FR-004, CR-SC-001 | Use the same work across its review window, expiry, missing or altered retained evidence and retraction. | Metadata uses are limited to the verified window with matching bytes. The report never establishes empirical applicability. |
