"""Verify Long Haul tool and edit-generation intake against retained sources."""

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXTERNAL = ROOT / "references/external"


class ToolsIntakeTests(unittest.TestCase):
    def test_registered_sources_match_retained_revisions(self):
        audit = json.loads((EXTERNAL / "long-haul-tools-intake-audit-2026-12-28.json").read_bytes())
        lines = (EXTERNAL / "works.jsonl").read_bytes().splitlines(keepends=True)
        self.assertEqual(hashlib.sha256(b"".join(lines[:436])).hexdigest(), audit["prior_registry_sha256"])
        works = {w["id"]: w for w in map(json.loads, lines)}
        self.assertEqual([row["work_id"] for row in audit["works"]], [f"KWRK-{i:06d}" for i in range(437, 451)])
        self.assertEqual(len({row["arxiv_revision"] for row in audit["works"] if "arxiv_revision" in row}), 13)
        for row in audit["works"]:
            with self.subTest(work=row["work_id"]):
                work = works[row["work_id"]]
                ids = work["canonical_identifiers"]
                if row["work_id"] == "KWRK-000450":
                    self.assertEqual(row["doi"], "10.24963/ijcai.2026/267")
                    self.assertEqual(ids, {"doi": row["doi"]})
                    self.assertEqual(work["source_url"], row["source_url"])
                    self.assertEqual(work["title"], row["title"])
                    continue
                key = ids["arxiv"]
                meta = json.loads((ROOT / "arxiv" / f"{key}-meta.json").read_bytes())
                self.assertEqual(row["arxiv_revision"], meta["id"])
                self.assertTrue(meta["id"].startswith(key + "v"))
                self.assertEqual(row["title"], meta["title"])
                self.assertEqual(work["title"], meta["title"])
                self.assertEqual(work["authors"], meta["authors"])
                self.assertEqual(work["publication_date"], meta["published"])
                self.assertEqual(work["source_url"], row["source_url"])
                self.assertEqual(work["source_url"], meta["links"]["abs"])
                self.assertEqual(meta["links"]["pdf"], "https://arxiv.org/pdf/" + meta["id"])
                with (ROOT / "arxiv" / f"{key}.pdf").open("rb") as pdf:
                    self.assertEqual(hashlib.file_digest(pdf, "sha256").hexdigest(), row["pdf_sha256"])
                if "anthology" in ids:
                    self.assertEqual(row["proceedings_url"], "https://aclanthology.org/" + ids["anthology"] + "/")
                    self.assertEqual(ids["doi"], "10.18653/v1/" + ids["anthology"])
                elif "pmlr" in ids:
                    self.assertEqual(row["proceedings_url"], "https://proceedings.mlr.press/" + ids["pmlr"] + ".html")
                else:
                    self.assertNotIn("proceedings_url", row)


if __name__ == "__main__":
    unittest.main()
