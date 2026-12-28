"""Check the public Long Haul source intake without contacting publishers."""

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTERNAL = ROOT / "references/external"


class LongHaulIntakeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.audit = json.loads((EXTERNAL / "long-haul-intake-audit-2026-12-28.json").read_text("utf-8"))
        cls.rows = cls.audit["works"]
        cls.lines = (EXTERNAL / "works.jsonl").read_bytes().replace(b"\r\n", b"\n").splitlines(keepends=True)
        cls.works = {w["id"]: w for w in map(json.loads, cls.lines)}

    def test_append_only_intake(self):
        self.assertEqual(hashlib.sha256(b"".join(self.lines[:374])).hexdigest(),
                         "7e17894770ab3ffa5bac8af16c540e13f1df252830eccdf141d8e59034efd197")
        self.assertEqual(len(self.rows), 110)
        self.assertEqual(len({r["work_id"] for r in self.rows}), 110)
        added = {r["work_id"] for r in self.rows if r["registration"] == "new"}
        self.assertEqual(added, {f"KWRK-{n:06d}" for n in range(375, 437)})
        for row in self.rows:
            self.assertEqual(self.works[row["work_id"]]["title"].casefold(), row["title"].casefold())

    def test_selected_revisions_and_pdf_bytes(self):
        retained = [r for r in self.rows if "arxiv_revision" in r]
        self.assertEqual(len(retained), 97)
        self.assertEqual({r["arxiv_revision"] for r in retained if r.get("requested_reading")}, {
            "2411.12580v2", "2410.19034v2", "2510.24256v2", "2510.02375v3", "2601.07372v2", "2410.23123v2",
        })
        for row in retained:
            with self.subTest(work=row["work_id"]):
                revision = row["arxiv_revision"]
                key = revision.split("v")[0]
                work = self.works[row["work_id"]]
                self.assertEqual(work["canonical_identifiers"]["arxiv"], key)
                meta = json.loads((ROOT / "arxiv" / f"{key}-meta.json").read_text("utf-8"))
                self.assertEqual(meta["id"], revision)
                self.assertEqual(meta["title"], row["title"])
                self.assertEqual(meta["authors"], row.get("retained_revision_authors", work["authors"]))
                self.assertEqual(meta["links"]["abs"], row["source_url"])
                self.assertEqual(meta["links"]["pdf"], f"https://arxiv.org/pdf/{revision}")
                with (ROOT / "arxiv" / f"{key}.pdf").open("rb") as pdf:
                    self.assertEqual(hashlib.file_digest(pdf, "sha256").hexdigest(), row["pdf_sha256"])

    def test_citation_scope(self):
        github = self.audit["github"]
        self.assertEqual(sum(github["pages"]["issues_including_pulls"]), github["issues"] + github["pull_requests"])
        self.assertEqual(sum(github["pages"]["issue_comments"]), github["comments"])
        explicit = [row for row in self.rows if "explicit_references" in row]
        self.assertEqual(len(explicit), 67)
        for row in explicit:
            for reference, issues in row["explicit_references"].items():
                self.assertIn(reference, (row["arxiv_revision"], row["arxiv_revision"].split("v")[0]))
                self.assertTrue(issues and all(0 < n <= github["through_number"] for n in issues))


if __name__ == "__main__":
    unittest.main()
