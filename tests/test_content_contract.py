"""Machine content invariants, distinct from scientific correctness."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from content_contract import validate_record, validate_contracts, validate_output
from arf import load_json


class ContentContracts(unittest.TestCase):
    def setUp(self):
        self.record = json.loads((ROOT / "templates/machine-handoff.json").read_text(encoding="utf-8"))

    def test_exact_identifier_unknown_and_evidence_status_survive(self):
        self.record["status"] = "FAIL"
        validate_record(self.record, "sequence_qc")
        roundtrip = load_json(json.dumps(self.record).encode())
        self.assertEqual(roundtrip["data"]["records"][0]["sample_id"], "001")
        self.assertIsNone(roundtrip["data"]["records"][0]["length_nt"])
        self.assertEqual(roundtrip["status"], "FAIL")

    def test_invalid_machine_fields_rejected(self):
        for key, value in (("audience","human"),("schema","unknown/2"),("artifact_id","wrong"),
                           ("data",[]),("provenance",{}),("status","complete"),
                           ("limitations","none"),("contradictions",[1]),("human_review","approved"),
                           ("data",{"value":float("nan")})):
            record = copy.deepcopy(self.record)
            record[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate_record(record, "sequence_qc")

    def test_duplicate_json_keys_rejected(self):
        with self.assertRaises(ValueError):
            load_json(b'{"status":"FAIL","status":"PASS"}')

    def test_human_markdown_accepts_links_but_rejects_payload(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "report.md"
            contract = {"audience":"human", "encoding":"markdown"}
            path.write_text("[Evidence](results.json) supports only a preliminary finding.", encoding="utf-8")
            validate_output(path, "report", contract)
            for text in ('{"status":"PASS"}', '```json\n{}\n```', ''):
                path.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    validate_output(path, "report", contract)

    def test_missing_contract_or_unknown_version_rejected(self):
        spec = json.loads((ROOT / "workflows/literature-evidence-summary.json").read_text(encoding="utf-8"))
        spec["stages"][0]["output_contracts"].pop("search_log")
        with self.assertRaises(ValueError):
            validate_contracts(spec)
        spec["content_contract"] = "future/99"
        with self.assertRaises(ValueError):
            validate_contracts(spec)
