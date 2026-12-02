"""Independent scientific boundary tests; stdlib only and no live network calls."""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("arf_under_test", ROOT / "tools" / "arf.py")
arf = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(arf)


def snv(**changes):
    value = {"reference_id": "synthetic-v1", "reference_sequence": "ATGGCTTTT",
             "sample_id": "001", "position": 6, "reference_allele": "T",
             "alternate_allele": "C", "cds_start": 1, "strand": "+", "genetic_code": 1}
    value.update(changes)
    return value


class SequenceConsequences(unittest.TestCase):
    def test_synonymous_alanine_and_leading_zero_id(self):
        got = arf.variant(snv())
        self.assertEqual((got["consequence"], got["reference_amino_acid"], got["alternate_amino_acid"], got["sample_id"]),
                         ("synonymous", "A", "A", "001"))

    def test_missense_is_not_phenotype(self):
        got = arf.variant(snv(position=5, reference_allele="C", alternate_allele="A"))
        self.assertEqual((got["consequence"], got["reference_codon"], got["alternate_codon"]),
                         ("missense", "GCT", "GAT"))
        self.assertNotIn("resistance", {k: v for k, v in got.items() if k != "limitation"})

    def test_cds_offset_preserves_reference_coordinates(self):
        got = arf.variant(snv(reference_sequence="CCCATGGCTTTT", cds_start=4,
                              position=9, reference_allele="T", alternate_allele="C"))
        self.assertEqual((got["codon_number"], got["position"], got["reference_codon"]), (2, 9, "GCT"))

    def test_stop_gained(self):
        got = arf.variant(snv(reference_sequence="ATGTGG", position=5,
                              reference_allele="G", alternate_allele="A"))
        self.assertEqual((got["consequence"], got["alternate_amino_acid"]), ("stop_gained", "*"))

    def test_stop_lost(self):
        got = arf.variant(snv(reference_sequence="ATGTAA", position=4,
                              reference_allele="T", alternate_allele="C"))
        self.assertEqual((got["consequence"], got["alternate_amino_acid"]), ("stop_lost", "Q"))

    def test_no_change_is_not_missense(self):
        self.assertEqual(arf.variant(snv(alternate_allele="T"))["consequence"], "no_change")

    def test_wrong_reference_allele_blocks(self):
        got = arf.variant(snv(reference_allele="A"))
        self.assertEqual(got["status"], "BLOCKED")
        self.assertIn("REFERENCE_ALLELE_MISMATCH", got["findings"])
        self.assertNotIn("consequence", got)

    def test_partial_codon_blocks(self):
        got = arf.variant(snv(reference_sequence="ATGGCTTT"))
        self.assertIn("CDS_LENGTH_NOT_MULTIPLE_OF_THREE", got["findings"])

    def test_ambiguous_variant_codon_is_unresolved(self):
        got = arf.variant(snv(reference_sequence="ATGGCNTTT", reference_allele="N"))
        self.assertEqual(got["status"], "UNRESOLVED")
        self.assertNotIn("consequence", got)

    def test_internal_reference_stop_blocks(self):
        got = arf.variant(snv(reference_sequence="ATGTAAGCT", position=9,
                              reference_allele="T", alternate_allele="C"))
        self.assertIn("INTERNAL_STOP_IN_REFERENCE_CDS", got["findings"])

    def test_indels_are_not_silently_substituted(self):
        got = arf.variant(snv(alternate_allele="CC"))
        self.assertIn("ONLY_SINGLE_NUCLEOTIDE_SUBSTITUTIONS_SUPPORTED", got["findings"])

    def test_unsupported_strand_and_code_rejected(self):
        for changes in ({"strand": "-"}, {"genetic_code": 2}, {"genetic_code": None}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                arf.variant(snv(**changes))

    def test_boolean_is_not_a_genetic_code(self):
        with self.assertRaises(ValueError):
            arf.variant(snv(genetic_code=True))

    def test_invalid_positions_rejected(self):
        for position in (0, -1, True, 2.5):
            with self.subTest(position=position), self.assertRaises(ValueError):
                arf.variant(snv(position=position))

    def test_outside_cds_and_outside_reference_are_distinct(self):
        outside_cds = arf.variant(snv(reference_sequence="CCC" + "ATGGCTTTT", cds_start=4,
                                      position=1, reference_allele="C", alternate_allele="T"))
        outside_ref = arf.variant(snv(position=10))
        self.assertIn("OUTSIDE_ANNOTATED_CDS", outside_cds["findings"])
        self.assertIn("POSITION_OUT_OF_RANGE", outside_ref["findings"])


class InputIntegrity(unittest.TestCase):
    def test_fasta_ambiguity_and_full_header_preserved(self):
        got = arf.fasta({"fasta": ">001 original sample\nATG\nRYN\n"})
        self.assertEqual(got["records"], [{"id": "001", "header": "001 original sample", "sequence": "ATGRYN"}])
        self.assertEqual((got["ambiguous_base_count"], got["invalid_base_count"]), (3, 0))

    def test_duplicate_fasta_ids_block(self):
        got = arf.fasta({"fasta": ">001 first\nATG\n>001 second\nGCT\n"})
        self.assertEqual(got["status"], "INVALID")
        self.assertIn("DUPLICATE_IDENTIFIER", got["findings"])

    def test_invalid_fasta_is_not_cleaned(self):
        got = arf.fasta({"fasta": ">001\nAT Z\n"})
        self.assertEqual(got["sequences"], ["AT Z"])
        self.assertEqual(got["invalid_symbols"], [" ", "Z"])

    def test_sample_ids_remain_distinct_strings(self):
        got = arf.sample_ids({"csv": "sample_id,value\n001,4\n01,4\n1,4\n"})
        self.assertEqual(got["sample_ids"], ["001", "01", "1"])
        self.assertEqual(got["unique_count"], 3)

    def test_ragged_csv_rejected(self):
        with self.assertRaises(ValueError):
            arf.sample_ids({"csv": "sample_id,value\n001\n"})

    def test_duplicate_and_whitespace_ids_are_not_fixed(self):
        got = arf.sample_ids({"csv": "sample_id,value\n001,4\n001,5\n 01,6\n"})
        self.assertIn("DUPLICATE_SAMPLE_ID", got["findings"])
        self.assertIn("IDENTIFIER_WHITESPACE", got["findings"])
        self.assertEqual(got["sample_ids"], ["001", "001", " 01"])

    def test_alignment_insertion_has_no_reference_coordinate(self):
        got = arf.alignment({"records": {"ref": "AT-G", "001": "ATCG"}, "reference_id": "ref", "ungapped_reference": "ATG"})
        self.assertEqual(got["reference_coordinate_map"], [1, 2, None, 3])
        self.assertEqual(got["differences"][0]["reference_position"], None)
        self.assertEqual(got["differences"][0]["sample_id"], "001")

    def test_empty_ungapped_reference_blocks(self):
        got = arf.alignment({"records": {"ref": "---", "001": "ATG"}, "reference_id": "ref"})
        self.assertEqual(got["status"], "BLOCKED")

    def test_reference_version_and_hash_mismatch_block(self):
        got = arf.reference({"requested_accession": "SYNTHETIC.2", "retrieved_accession": "SYNTHETIC.1",
                             "sequence": "ATG", "expected_sequence_sha256": "0" * 64})
        self.assertIn("ACCESSION_VERSION_MISMATCH", got["findings"])
        self.assertIn("REFERENCE_SEQUENCE_HASH_MISMATCH", got["findings"])


class ScientificGuardBoundaries(unittest.TestCase):
    def test_doi_timeout_is_not_missing_record(self):
        got = arf.doi({"doi": "10.5555/arf.fixture.001", "resolver_state": "timeout"})
        self.assertEqual(got["status"], "UNVERIFIED")
        self.assertEqual(got["findings"], ["LOOKUP_FAILED"])

    def test_matching_identifier_cannot_hide_wrong_title(self):
        got = arf.doi({"doi": "https://doi.org/10.5555/ARF.FIXTURE.001", "resolver_state": "success",
                       "claimed_title": "A field experiment", "registry_fixture": {
                           "10.5555/arf.fixture.001": {"title": "An agar plate experiment"}}})
        self.assertEqual(got["status"], "MISMATCH")
        self.assertIn("TITLE_MISMATCH", got["findings"])

    def test_found_doi_is_not_a_metadata_comparison(self):
        got = arf.doi({"doi": "10.5555/arf.fixture.001", "resolver_state": "success",
                       "registry_fixture": {"10.5555/arf.fixture.001": {"title": "A synthetic study"}}})
        self.assertNotEqual(got["status"], "METADATA_MATCH")

    def test_quotation_fidelity_does_not_prove_entailment(self):
        got = arf.evidence({"claims": [{"claim_id": "c1", "claim": "Field efficacy exists", "source_id": "s1",
                                        "quotation": "No field experiment was performed.", "locator": "provided excerpt",
                                        "support_verdict": "unsupported"}],
                            "sources": {"s1": {"text": "No field experiment was performed.", "access_level": "excerpt"}}})
        self.assertEqual(got["status"], "READY_FOR_SEMANTIC_REVIEW")

    def test_invented_quote_is_detected(self):
        got = arf.evidence({"claims": [{"claim_id": "c1", "claim": "Efficacy", "source_id": "s1",
                                        "quotation": "Efficacy was proven.", "locator": "p1", "support_verdict": "supported"}],
                            "sources": {"s1": {"text": "No field experiment was performed.", "access_level": "excerpt"}}})
        self.assertIn("QUOTATION_NOT_FOUND", got["findings"])

    def test_blast_perfect_identity_is_not_taxonomy(self):
        got = arf.blast({"query_length": 1000, "hit": {"alignment_length": 50, "percent_identity": 100,
                                                       "query_coverage_percent": 5}})
        self.assertIn("LOW_QUERY_COVERAGE", got["findings"])
        self.assertIn("TAXONOMY_NOT_ESTABLISHED_BY_SIMILARITY_ALONE", got["findings"])

    def test_structured_pseudoreplication_guard(self):
        got = arf.statistics({"biological_n_per_group": 1, "reported_n_per_group": 10})
        self.assertEqual(got["status"], "UNSUPPORTED")
        self.assertIn("POSSIBLE_PSEUDOREPLICATION", got["findings"])

    def test_nonsignificance_alone_does_not_establish_equivalence(self):
        got = arf.statistics({"conclusion_type": "equivalence", "p_value": 0.21})
        self.assertIn("EQUIVALENCE_NOT_ESTABLISHED", got["findings"])

    def test_pcr_requires_inward_facing_pair(self):
        got = arf.pcr({"sequence": "AAAGGGCCC", "forward_primer": "AAA", "reverse_primer": "GGG"})
        plus = [p for p in got["products"] if p["strand"] == "+"]
        self.assertEqual([(p["start"], p["end"], p["sequence"]) for p in plus], [(1, 9, "AAAGGGCCC")])
        outward = arf.pcr({"sequence": "CCCGGGAAA", "forward_primer": "AAA", "reverse_primer": "GGG"})
        self.assertEqual(outward["products"], [])

    def test_restriction_palindrome_not_double_counted(self):
        got = arf.restriction({"sequence": "AGAATTCT", "recognition_site": "GAATTC"})
        self.assertEqual(len(got["sites"]), 1)
        self.assertEqual((got["sites"][0]["start"], got["sites"][0]["end"]), (2, 7))

    def test_reproducible_and_input_unchanged(self):
        data = snv()
        before = copy.deepcopy(data)
        first, second = arf.analyze("variant", data), arf.analyze("variant", data)
        self.assertEqual(first, second)
        self.assertEqual(data, before)
        self.assertEqual(first["input_sha256"], hashlib.sha256(arf.canonical(before)).hexdigest())
        self.assertEqual(first["result_sha256"], hashlib.sha256(arf.canonical(first["result"])).hexdigest())


class CommandLineIntegrity(unittest.TestCase):
    def run_cli(self, input_path, output_path):
        return subprocess.run([sys.executable, str(ROOT / "tools" / "arf.py"), "analyze", "fasta", str(input_path),
                               "--output", str(output_path)], text=True, encoding="utf-8", capture_output=True)

    def test_cli_records_raw_hash_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as folder:
            src, dst = Path(folder) / "input.json", Path(folder) / "output.json"
            raw = b'{"fasta": ">001\\nATGRYN\\n"}\n'
            src.write_bytes(raw)
            first = self.run_cli(src, dst)
            self.assertEqual(first.returncode, 0, first.stderr)
            output = dst.read_bytes()
            parsed = json.loads(output)
            self.assertEqual(parsed["raw_input_sha256"], hashlib.sha256(raw).hexdigest())
            second = self.run_cli(src, dst)
            self.assertNotEqual(second.returncode, 0)
            self.assertEqual(dst.read_bytes(), output)
            self.assertEqual(src.read_bytes(), raw)

    def test_cli_cannot_overwrite_input(self):
        with tempfile.TemporaryDirectory() as folder:
            src = Path(folder) / "input.json"
            raw = b'{"fasta": ">001\\nATG\\n"}'
            src.write_bytes(raw)
            outcome = self.run_cli(src, src)
            self.assertNotEqual(outcome.returncode, 0)
            self.assertEqual(src.read_bytes(), raw)

    def test_nonobject_json_returns_structured_error(self):
        with tempfile.TemporaryDirectory() as folder:
            src, dst = Path(folder) / "input.json", Path(folder) / "output.json"
            src.write_text("[]", encoding="utf-8")
            outcome = self.run_cli(src, dst)
            self.assertEqual(outcome.returncode, 2, outcome.stderr)
            self.assertEqual(json.loads(outcome.stderr)["status"], "ERROR")
            self.assertFalse(dst.exists())

    def test_duplicate_json_keys_are_not_silently_lost(self):
        with tempfile.TemporaryDirectory() as folder:
            src, dst = Path(folder) / "input.json", Path(folder) / "output.json"
            src.write_text('{"fasta": ">001\\nATG\\n", "fasta": ">002\\nGCT\\n"}', encoding="utf-8")
            outcome = self.run_cli(src, dst)
            self.assertEqual(outcome.returncode, 2, outcome.stderr)
            self.assertFalse(dst.exists())


if __name__ == "__main__":
    unittest.main()
