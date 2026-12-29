"""Keep the NOOA source revision tied to the retained paper and the work registry."""

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTERNAL = ROOT / "references/external"


class NooaIntakeTests(unittest.TestCase):
    def test_pinned_paper_matches_registry(self):
        audit = json.loads((EXTERNAL / "long-haul-nooa-intake-audit-2026-12-29.json").read_bytes())
        lines = (EXTERNAL / "works.jsonl").read_bytes().splitlines(keepends=True)
        self.assertEqual(hashlib.sha256(b"".join(lines[:456])).hexdigest(), audit["prior_registry_sha256"])
        record, = audit["works"]
        key = "2607.20709"
        work, = [w for w in map(json.loads, lines) if w["canonical_identifiers"].get("arxiv") == key]
        meta = json.loads((ROOT / "arxiv" / f"{key}-meta.json").read_bytes())
        self.assertEqual(record["work_id"], "KWRK-000457")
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
