"""Keep the execution-feedback revisions tied to the retained papers and the work registry."""

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTERNAL = ROOT / "references/external"


class FeedbackIntakeTests(unittest.TestCase):
    def test_pinned_paper_matches_registry(self):
        audit = json.loads((EXTERNAL / "long-haul-feedback-intake-audit-2026-12-29.json").read_bytes())
        lines = (EXTERNAL / "works.jsonl").read_bytes().splitlines(keepends=True)
        self.assertEqual(hashlib.sha256(b"".join(lines[:457])).hexdigest(), audit["prior_registry_sha256"])
        keys = ["2607.26117", "2611.09212", "2612.02313", "2607.05197"]
        self.assertEqual(len(audit["works"]), len(keys))
        for number, (record, key) in enumerate(zip(audit["works"], keys), 458):
            with self.subTest(key=key):
                self.check_record(lines, record, key, number)

    def check_record(self, lines, record, key, number):
        work, = [w for w in map(json.loads, lines) if w["canonical_identifiers"].get("arxiv") == key]
        meta = json.loads((ROOT / "arxiv" / f"{key}-meta.json").read_bytes())
        self.assertEqual(record["work_id"], f"KWRK-{number:06}")
        self.assertEqual(record["work_id"], work["id"])
        self.assertEqual(meta["id"], key + "v1")
        self.assertEqual(record["arxiv_revision"], meta["id"])
        self.assertEqual(record["title"], work["title"])
        self.assertEqual(meta["title"], work["title"])
        self.assertEqual(meta["authors"], work["authors"])
        self.assertEqual(meta["published"], work["publication_date"])
        self.assertEqual(record["source_url"], work["source_url"])
        self.assertEqual(meta["links"]["abs"], work["source_url"])
        for kind in ("abs", "pdf"):
            self.assertEqual(meta["links"][kind], f"https://arxiv.org/{kind}/{meta['id']}")
        with (ROOT / "arxiv" / f"{key}.pdf").open("rb") as source:
            self.assertEqual(hashlib.file_digest(source, "sha256").hexdigest(), record["pdf_sha256"])


if __name__ == "__main__":
    unittest.main()
