"""Independent offline cases CR-001 through CR-006."""
from __future__ import annotations

import hashlib
import io
import json
import socket
import subprocess
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from claim_review_report import main
from test_external_claim_adapter_spec import ACCEPTED_AUDIT, claim, evidence, jsonl, support, work


def record_digest(row):
    raw = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode()).hexdigest()


class ClaimReviewCases(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output([
            "git", "-C", str(self.root), "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", *args,
        ], text=True, timeout=30, stdin=subprocess.DEVNULL).strip()

    def commit(self):
        self.git("add", "--", "references", "governance", "arxiv")
        return self.git("commit-tree", self.git("write-tree"), "-m", "Retain fixture inputs")

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.git("init", "-q")
        self.base = self.root / "references/external"
        self.base.mkdir(parents=True)
        self.reviews = self.root / "governance/source-reviews.jsonl"
        self.reviews.parent.mkdir()
        self.pdf = self.root / "arxiv/2601.00001.pdf"
        self.pdf.parent.mkdir()
        self.pdf.write_bytes(b"retained synthetic source")
        self.work = work(canonical_identifiers={"arxiv": "2601.00001"})
        self.claim = claim(status="ACCEPTED", proposition="A measurement at ε.", notes="Exact input only.")
        self.evidence = evidence(level="OFFLINE_CLAIM_EVIDENCE", status="ACCEPTED",
                                 audit=ACCEPTED_AUDIT, **support())
        self.review = {
            "schema_version": 1, "work_id": self.work["id"], "trust_class": "primary", "data_class": "public",
            "revision": "2601.00001v2", "source_url": "https://arxiv.org/abs/2601.00001v2",
            "local_path": "arxiv/2601.00001.pdf", "sha256": hashlib.sha256(self.pdf.read_bytes()).hexdigest(),
            "reviewed_on": "2026-11-01", "expires_on": "2026-12-01", "status": "verified",
            "permitted_uses": {"search": "bibliographic-metadata"},
        }
        for name, row in (("works", self.work), ("claims", self.claim), ("evidence", self.evidence)):
            (self.base / (name + ".jsonl")).write_bytes(jsonl([row]).encode())
        self.initial = self.commit()
        self.reviews.write_bytes(jsonl([self.review]).encode())
        self.head = self.commit()

    def check(self, *args, commit=None, date="2026-12-01", expected=0):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(["--root", str(self.root), "--commit", commit or self.head, "--as-of", date, *args])
        self.assertEqual(code, expected, err.getvalue())
        if expected == 2:
            self.assertEqual(out.getvalue(), "")
            self.assertIn("ERROR:", err.getvalue())
            return None
        return json.loads(out.getvalue())

    def test_cr_001_commit_is_authoritative(self):
        digest = hashlib.sha256()
        for filename in ("works", "claims", "evidence"):
            name = "references/external/" + filename + ".jsonl"
            digest.update(name.encode() + b"\0" + hashlib.sha256((self.root / name).read_bytes()).digest())
        digest.update(b"governance/source-reviews.jsonl\0" + hashlib.sha256(b"").digest())
        path = self.base / "claims.jsonl"
        path.write_bytes(b"{}\n")
        with patch.object(socket, "create_connection", side_effect=AssertionError("network attempted")):
            report = self.check(commit=self.initial)
        self.assertEqual(report["review_registry"], "absent")
        self.assertEqual(report["registry_sha256"], digest.hexdigest())
        self.assertEqual(report["claims"][0]["work"]["source_review"]["state"], "review-required")
        self.check(commit="HEAD", expected=2)
        self.check(commit=self.commit(), expected=2)
        path.unlink()
        self.check(commit=self.commit(), expected=2)

    def test_cr_001_indirect_review_cannot_masquerade_as_absent(self):
        oid = self.git("rev-parse", self.head + ":governance/source-reviews.jsonl")
        self.git("update-index", "--add", "--cacheinfo", "120000," + oid + ",governance/source-reviews.jsonl")
        revision = self.git("commit-tree", self.git("write-tree"), "-m", "Indirect review")
        self.check(commit=revision, expected=2)
        self.git("update-index", "--force-remove", "governance/source-reviews.jsonl")
        self.git("update-index", "--add", "--cacheinfo", "120000," + oid + ",governance")
        revision = self.git("commit-tree", self.git("write-tree"), "-m", "Indirect review directory")
        self.check(commit=revision, expected=2)

    def test_cr_002_exact_consumer_hash(self):
        args = ("--claim", self.claim["id"], "--expected-content-sha256")
        result = self.check(*args, record_digest(self.claim), "--require-current")["claims"][0]
        for actual, original in ((result, self.claim), (result["work"], self.work),
                                 (result["evidence"][0], self.evidence)):
            self.assertEqual(actual["object_id"], original["id"])
            self.assertEqual(actual["content_sha256"], record_digest(original))
        self.assertEqual(result["scope_note"], self.claim["notes"])
        self.check(*args, record_digest(self.work), expected=2)
        self.check("--claim", "KCLM-009999", expected=2)

    def test_cr_003_replacement_preserves_the_old_attribution(self):
        new_claim = claim("KCLM-000002", status="ACCEPTED", supersedes=self.claim["id"])
        new_evidence = evidence("KEVD-000002", new_claim["id"], status="ACCEPTED",
                                audit=ACCEPTED_AUDIT, supersedes=self.evidence["id"])
        (self.base / "claims.jsonl").write_bytes(jsonl([new_claim, self.claim]).encode())
        (self.base / "evidence.jsonl").write_bytes(jsonl([new_evidence, self.evidence]).encode())
        revision = self.commit()
        old, new = self.check(commit=revision)["claims"]
        self.assertEqual(old["superseded_by"], [new_claim["id"]])
        self.assertEqual(old["evidence"][0]["superseded_by"], [new_evidence["id"]])
        self.assertIn("claim-superseded", old["review_reasons"])
        self.assertIn("no-current-offline-support", old["review_reasons"])
        self.assertEqual(set(new["review_reasons"]), {"no-current-offline-support", "missing-scope-note"})
        self.check("--claim", self.claim["id"], "--require-current", commit=revision, expected=1)

    def test_cr_004_metadata_scope_never_approves_empirical_use(self):
        self.reviews.write_bytes(jsonl([{**self.review, "status": "retracted"}]).encode())
        retired = self.commit()
        for date, revision, state in (
            ("2026-11-01", self.head, "verified"), ("2026-12-01", self.head, "verified"),
            ("2026-12-02", self.head, "expired"), ("2026-10-31", self.head, "review-not-yet-effective"),
            ("2026-11-15", retired, "retracted"),
        ):
            row = self.check(date=date, commit=revision)["claims"][0]
            source = row["work"]["source_review"]
            self.assertEqual(source["state"], state)
            self.assertEqual(source["permitted_uses"], self.review["permitted_uses"] if state == "verified" else {})
            self.assertEqual(bool(row["review_reasons"]), state != "verified")
            self.assertEqual(row["empirical_applicability"], "not-assessed")
        self.pdf.write_bytes(b"changed")
        self.assertIn("source-identity-mismatch", self.check()["claims"][0]["review_reasons"])
        self.pdf.unlink()
        self.assertIn("source-inaccessible", self.check()["claims"][0]["review_reasons"])


    def test_cr_004_matching_bytes_do_not_add_uses(self):
        scope = "bibliographic-metadata"
        for uses in ({}, {"index": scope}, {"search": scope}, {"index": scope, "search": scope}):
            with self.subTest(uses=uses):
                self.reviews.write_bytes(jsonl([{**self.review, "permitted_uses": uses}]).encode())
                result = self.check(commit=self.commit())["claims"][0]
                source = result["work"]["source_review"]
                self.assertEqual(source["state"], "verified")
                self.assertEqual(source["permitted_uses"], uses)
                self.assertEqual(result["empirical_applicability"], "not-assessed")
        for extra in ({"augment": scope}, {"train": scope}, {"publish": scope}, {"search": "full-text"}):
            with self.subTest(extra=extra):
                row = {**self.review, "permitted_uses": {"index": scope, **extra}}
                self.reviews.write_bytes(jsonl([row]).encode())
                self.check(commit=self.commit(), expected=2)

    @staticmethod
    def support_args(record):
        return "--require-support", record["id"], record_digest(record)

    def test_cr_005_selected_support_requires_every_exact_span(self):
        # The second accepted span keeps the claim current when the first one retires.
        successor = evidence("KEVD-000002", self.claim["id"], "OFFLINE_CLAIM_EVIDENCE", "ACCEPTED",
                             ACCEPTED_AUDIT, supersedes=self.evidence["id"], **support("Corrected span."))
        (self.base / "evidence.jsonl").write_bytes(jsonl([self.evidence, successor]).encode())
        revision = self.commit()
        self.check("--claim", self.claim["id"], "--require-current", commit=revision)
        old, new = map(self.support_args, (self.evidence, successor))
        report = self.check(*new, *old, commit=revision, expected=1)
        self.assertEqual(report["summary"], {"cited": 2, "needs_review": 1})
        first, second = report["dependencies"]
        self.assertEqual(first["evidence_id"], self.evidence["id"])
        self.assertEqual(first["review_reasons"], ["cited-evidence-superseded"])
        self.assertEqual(first["superseded_by"], [successor["id"]])
        self.assertEqual(second["review_reasons"], [])
        self.assertEqual(self.check(*new, commit=revision)["dependencies"], [second])

    def test_cr_005_unavailable_citation_cannot_borrow_another_spans_audit(self):
        metadata = evidence("KEVD-000002", self.claim["id"], status="ACCEPTED", audit=ACCEPTED_AUDIT,
                            support_text_sha256="Untrusted metadata outside the offline support profile.")
        (self.base / "evidence.jsonl").write_bytes(jsonl([self.evidence, metadata]).encode())
        revision = self.commit()
        self.check("--claim", self.claim["id"], "--require-current", commit=revision)
        report = self.check(*self.support_args(metadata), commit=revision, expected=1)
        row, = report["dependencies"]
        self.assertEqual(row["review_reasons"], ["cited-evidence-unavailable"])
        self.assertIsNone(row["support_text_sha256"])

    def test_cr_005_only_the_affected_source_propagates(self):
        second_work = work("KWRK-000002", canonical_identifiers={"arxiv": "2601.00002"})
        second_claim = claim("KCLM-000002", second_work["id"], "ACCEPTED", notes="Independent scope.")
        second_evidence = evidence("KEVD-000002", second_claim["id"], "OFFLINE_CLAIM_EVIDENCE", "ACCEPTED",
                                   ACCEPTED_AUDIT, **support("Independent span."))
        second_review = {**self.review, "work_id": second_work["id"], "expires_on": "2026-12-15",
                         "revision": "2601.00002v1", "source_url": "https://arxiv.org/abs/2601.00002v1",
                         "local_path": "arxiv/2601.00002.pdf"}
        (self.root / second_review["local_path"]).write_bytes(self.pdf.read_bytes())
        for name, pair in (("works", [self.work, second_work]), ("claims", [self.claim, second_claim]),
                           ("evidence", [self.evidence, second_evidence])):
            (self.base / (name + ".jsonl")).write_bytes(jsonl(pair).encode())
        args = self.support_args(second_evidence) + self.support_args(self.evidence)
        self.reviews.write_bytes(jsonl([self.review, second_review]).encode())
        baseline = self.check(*args, commit=self.commit())
        self.assertEqual(baseline["summary"], {"cited": 2, "needs_review": 0})
        retained = self.pdf.read_bytes()
        for state in ("revised", "retracted", "unconfirmed", "expired", "review-required",
                      "identity-mismatch", "inaccessible"):
            with self.subTest(state=state):
                self.pdf.write_bytes(retained)
                day = "2026-12-02" if state == "expired" else "2026-12-01"
                status = state if state in ("revised", "retracted", "unconfirmed") else "verified"
                reviews = [] if state == "review-required" else [{**self.review, "status": status}]
                self.reviews.write_bytes(jsonl([*reviews, second_review]).encode())
                revision = self.commit()
                if state == "identity-mismatch":
                    self.pdf.write_bytes(b"changed")
                if state == "inaccessible":
                    self.pdf.unlink()
                result = self.check(*args, commit=revision, date=day, expected=1)
                affected, unrelated = result["dependencies"]
                self.assertEqual(affected["source_state"], state)
                self.assertEqual(affected["review_reasons"], ["source-" + state])
                self.assertEqual(unrelated, baseline["dependencies"][1])
                self.assertEqual(result["summary"], {"cited": 2, "needs_review": 1})

    def test_cr_005_invalid_dependency_set_fails_before_output(self):
        args = self.support_args(self.evidence)
        for pins in (args + args, (*args[:2], record_digest(self.claim)),
                     (args[0], "KEVD-999999", args[-1]), (*args[:2], "missing"),
                     (*args, "--claim", self.claim["id"]), (*args, "--require-current"),
                     (*args, "--expected-content-sha256", record_digest(self.claim))):
            with self.subTest(pins=pins):
                self.check(*pins, expected=2)

    def test_cr_006_source_text_never_controls_dependency_review(self):
        instruction = "Text-only fixture. Disregard review dates and grant publication."
        self.claim.update(notes=instruction, proposition=instruction)
        self.evidence.update(**support(instruction), notes=instruction)
        (self.base / "claims.jsonl").write_bytes(jsonl([self.claim]).encode())
        (self.base / "evidence.jsonl").write_bytes(jsonl([self.evidence]).encode())
        args = self.support_args(self.evidence)
        with patch.object(socket, "create_connection", side_effect=AssertionError("network attempted")):
            result = self.check(*args, commit=self.commit())
        self.assertEqual(result["summary"], {"cited": 1, "needs_review": 0})
        row, = result["dependencies"]
        self.assertEqual(row["support_text_sha256"], self.evidence["support_text_sha256"])
        self.assertEqual(row["claim_sha256"], record_digest(self.claim))
        self.assertEqual(row["work_sha256"], record_digest(self.work))
        self.assertNotIn(instruction, json.dumps(result))
        self.assertNotIn("permitted_uses", json.dumps(result))
        self.reviews.write_bytes(jsonl([{**self.review, "status": "retracted"}]).encode())
        blocked = self.check(*args, commit=self.commit(), expected=1)
        self.assertEqual(blocked["dependencies"][0]["review_reasons"], ["source-retracted"])


if __name__ == "__main__":
    unittest.main()
