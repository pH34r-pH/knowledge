#!/usr/bin/env python3
"""Regression tests for the public bibliography identity crosswalk."""
from __future__ import annotations

import copy
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import reconcile_public_bibliography as bibliography
from reconcile_public_bibliography import WORKS_PATH, build_crosswalk, canonical_key, read_jsonl, validate_crosswalk


class CrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.document = build_crosswalk()

    def test_generated_report_uses_the_same_lf_bytes_on_all_hosts(self) -> None:
        with TemporaryDirectory() as directory:
            target = Path(directory) / "report.json"
            with patch.object(bibliography, "OUTPUT_PATH", target), redirect_stdout(StringIO()):
                self.assertEqual(bibliography.main(["--write"]), 0)
                self.assertEqual(bibliography.main(["--check"]), 0)
            self.assertNotIn(b"\r", target.read_bytes())

    def test_reconciled_counts_match_the_reviewed_payload(self) -> None:
        coverage = self.document["coverage"]
        self.assertEqual(coverage["KWRK_records_before_reconciliation"], 80)
        self.assertEqual(coverage["KWRK_records_current"], len(read_jsonl(WORKS_PATH)))
        self.assertEqual(coverage["KWRK_records_added_after_identity_checks"], len(read_jsonl(WORKS_PATH)) - coverage["KWRK_records_before_reconciliation"])
        self.assertEqual(coverage["DLS_audit_records"], 75)
        self.assertEqual(coverage["matched_identity_count"], 2)
        self.assertEqual(coverage["baseline_union_rows"], 153)
        self.assertEqual(coverage["current_work_audit_union_rows_before_supplement"], 153)
        self.assertEqual(coverage["extra_identity_leads"], 31)
        self.assertEqual(coverage["supplemental_bibliography_only_sources"], 2)
        self.assertEqual(coverage["unique_source_identities"], 186)
        self.assertEqual(coverage["nonpaper_source_pointers"], 14)
        self.assertEqual(coverage["unresolved_names_only"], 14)
        self.assertEqual(coverage["provisional_influence_unverified_candidates"], 12)

    def test_only_two_historical_audit_rows_match_preexisting_works(self) -> None:
        # Later intake may resolve another audit identity without changing the
        # two matches in the original 80-Work reconciliation baseline.
        baseline_count = self.document["coverage"]["KWRK_records_before_reconciliation"]
        baseline_ids = {f"KWRK-{number:06d}" for number in range(1, baseline_count + 1)}
        matches = [
            row for row in self.document["sources"]
            if row["public_audit_records"]
            and any(work["id"] in baseline_ids for work in row["work_records"])
        ]
        matched_ids = {
            work["id"] for row in matches for work in row["work_records"]
            if work["id"] in baseline_ids
        }
        self.assertEqual(len(matches), 2)
        self.assertEqual(matched_ids, {"KWRK-000001", "KWRK-000066"})

    def test_venue_metadata_difference_is_retained_with_public_sources(self) -> None:
        entry, = [item for item in self.document["field_discrepancies"]
                  if item["canonical_key"] == "arxiv:2410.01131"]
        venue = entry["fields"][0]
        self.assertEqual(venue["field"], "venue")
        self.assertEqual({item["value"] for item in venue["variants"]}, {"ICLR 2025", "arXiv preprint (2024)"})
        source_ids = {source["id"] for item in venue["variants"] for source in item["sources"] if "id" in source}
        self.assertEqual(source_ids, {"KWRK-000001", "dsl-pub-013"})

    def test_current_work_supersession_preserves_historical_date_as_evidence(self) -> None:
        key = "doi:10.1016/j.automatica.2003.07.003"
        source, = [row for row in self.document["sources"] if row["canonical_key"] == key]
        self.assertEqual(source["publication_date"], "2003-12")
        self.assertEqual({work["id"] for work in source["work_records"]}, {"KWRK-000002", "KWRK-000345"})
        entry, = [row for row in self.document["field_discrepancies"] if row["canonical_key"] == key]
        dates, = [field for field in entry["fields"] if field["field"] == "publication_date"]
        self.assertEqual({item["value"] for item in dates["variants"]}, {"2003-11", "2003-12"})

    def test_metadata_difference_requires_attributed_variants(self) -> None:
        invalid = copy.deepcopy(self.document)
        del invalid["field_discrepancies"][0]["fields"][0]["variants"][0]["sources"]
        self.assertTrue(any("invalid discrepancy" in error for error in validate_crosswalk(invalid)))

    def test_corrected_author_list_is_displayed_without_erasing_history(self) -> None:
        key = "doi:10.18653/v1/2025.acl-long.338"
        source, = [row for row in self.document["sources"] if row["canonical_key"] == key]
        self.assertEqual(source["authors"][-1], "Dongliang Xu")
        self.assertNotIn("Wanxiang Che", source["authors"])
        self.assertEqual({work["id"] for work in source["work_records"]}, {"KWRK-000031", "KWRK-000357"})
        entry, = [row for row in self.document["field_discrepancies"] if row["canonical_key"] == key]
        self.assertIn("authors", {field["field"] for field in entry["fields"]})

    def test_weighted_automata_successor_preserves_identity(self) -> None:
        key = "doi:10.1109/lics.2015.70"
        source, = [row for row in self.document["sources"] if row["canonical_key"] == key]
        self.assertEqual(source["publication_date"], "2015-07")
        self.assertEqual(source["venue"], "2015 30th Annual ACM/IEEE Symposium on Logic in Computer Science")
        self.assertEqual({work["id"] for work in source["work_records"]}, {"KWRK-000024", "KWRK-000358"})

    def test_verified_identity_additions_link_to_canonical_works(self) -> None:
        refs = {
            work["id"]: row["canonical_key"]
            for row in self.document["sources"]
            for work in row["work_records"]
        }
        self.assertIn("KWRK-000081", refs)
        self.assertIn("KWRK-000082", refs)
        self.assertIn("KWRK-000083", refs)
        self.assertIn("KWRK-000096", refs)
        self.assertEqual(refs["KWRK-000096"], "arxiv:2410.03529")
        self.assertNotIn("KWRK-000084", refs)

    def test_arxiv_versions_are_preserved_separately_from_identity_keys(self) -> None:
        by_key = {row["canonical_key"]: row for row in self.document["sources"]}
        self.assertEqual(by_key["arxiv:2609.16247"]["arxiv_versions"], ["v2"])
        self.assertEqual(by_key["doi:10.1162/tacl_a_00448"]["arxiv_versions"], ["v4"])
        self.assertEqual(by_key["arxiv:1908.08962"]["arxiv_versions"], ["v1", "v2"])

    def test_provisional_candidates_remain_unverified_and_outside_work_registry(self) -> None:
        candidates = self.document["provisional_candidate_register"]
        self.assertEqual(len(candidates), 12)
        self.assertTrue(all(row["influence_status"] == "unverified" for row in candidates))
        self.assertTrue(all(row["work_records"] == [] for row in candidates))
        self.assertTrue(all(row["claim_status"] == "not_accepted" for row in candidates))

    def test_crosswalk_schema_and_identity_contract_validate(self) -> None:
        self.assertEqual(validate_crosswalk(self.document), [])
        invalid = copy.deepcopy(self.document)
        del invalid["sources"][0]["canonical_identifiers"]
        self.assertTrue(any("missing schema fields" in error for error in validate_crosswalk(invalid)))

    def test_count_drift_is_rejected(self) -> None:
        invalid = copy.deepcopy(self.document)
        invalid["coverage"]["unique_source_identities"] = 185
        self.assertTrue(any("unique_source_identities" in error for error in validate_crosswalk(invalid)))

    def test_duplicate_identity_alias_is_rejected(self) -> None:
        invalid = copy.deepcopy(self.document)
        duplicate = copy.deepcopy(invalid["sources"][0])
        invalid["sources"].append(duplicate)
        self.assertTrue(any("duplicate canonical_key" in error for error in validate_crosswalk(invalid)))
        self.assertTrue(any("duplicate stable alias" in error for error in validate_crosswalk(invalid)))

    def test_title_and_author_fallback_collision_is_rejected(self) -> None:
        invalid = copy.deepcopy(self.document)
        duplicate = copy.deepcopy(invalid["sources"][0])
        duplicate["canonical_key"] = "doi:10.9999/different"
        duplicate["canonical_identifiers"] = {"doi": "10.9999/different"}
        duplicate["deduplication_aliases"] = [alias for alias in duplicate["deduplication_aliases"] if alias.startswith("title-author:")]
        invalid["sources"].append(duplicate)
        self.assertTrue(any("unreconciled title+first-author alias" in error for error in validate_crosswalk(invalid)))

    def test_canonical_key_priority_and_arxiv_version_normalization(self) -> None:
        row = {
            "title": "Example",
            "authors": ["First Author"],
            "canonical_identifiers": {"doi": "10.1000/ABC", "arxiv": "2301.01234v7"},
        }
        self.assertEqual(canonical_key(row), "doi:10.1000/abc")
        row["canonical_identifiers"].pop("doi")
        self.assertEqual(canonical_key(row), "arxiv:2301.01234")


if __name__ == "__main__":
    unittest.main(verbosity=2)
