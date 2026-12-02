"""Offline API failure injection and workflow-ledger gates; no agent execution."""
from __future__ import annotations

import copy
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import public_api as api
import workflow as wf


class Response:
    def __init__(self, body=b"{}", headers=None):
        self.body = body
        self.headers = headers or {"Content-Type": "application/json"}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self, size):
        return self.body[:size]


class Opener:
    def __init__(self, response=None, error=None):
        self.response, self.error, self.calls = response or Response(), error, []

    def open(self, request, timeout):
        self.calls.append((request, timeout))
        if self.error:
            raise self.error
        return self.response


def client(body=b"{}", error=None):
    opener = Opener(Response(body), error)
    return api.PublicClient(True, opener=opener), opener


class PublicApiBoundaries(unittest.TestCase):
    def test_network_disabled_without_opt_in(self):
        opener = Opener()
        c = api.PublicClient(False, opener=opener)
        with self.assertRaises(ValueError):
            c.get("https://api.crossref.org/works/example")
        self.assertEqual(opener.calls, [])

    def test_initial_endpoint_allowlist_rejects_unsafe_urls(self):
        c, opener = client()
        for url in ("http://api.crossref.org/", "https://example.org/", "file:///private.txt",
                    "https://user:password@api.crossref.org/", "https://api.crossref.org:444/",
                    "https://api.crossref.org.evil.invalid/"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                c.get(url)
        self.assertEqual(opener.calls, [])

    def test_redirects_apply_equivalent_endpoint_restrictions(self):
        handler = api.SafeRedirect()
        request = urllib.request.Request("https://api.crossref.org/works/example")
        for url in ("http://api.crossref.org/", "https://example.org/",
                    "https://user:password@api.crossref.org/", "https://api.crossref.org:444/"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                handler.redirect_request(request, None, 302, "Found", {}, url)
        allowed = handler.redirect_request(request, None, 302, "Found", {}, "https://api.crossref.org/new")
        self.assertEqual(allowed.full_url, "https://api.crossref.org/new")

    def test_timeout_is_not_record_absence(self):
        c, opener = client(error=TimeoutError("synthetic timeout"))
        got = c.get("https://api.crossref.org/works/example")
        self.assertEqual((got["status"], got["error_type"]), ("LOOKUP_FAILED", "TimeoutError"))
        self.assertNotIn("http_status", got)
        self.assertEqual(len(opener.calls), 1)

    def test_http_404_429_and_503_remain_distinct_without_retries(self):
        for code, expected in ((404, "NOT_FOUND_IN_SERVICE"), (429, "RATE_LIMITED"), (503, "HTTP_ERROR")):
            with self.subTest(code=code):
                error = urllib.error.HTTPError("https://api.crossref.org/works/example", code, "fixture", {"Retry-After": "60"}, None)
                c, opener = client(error=error)
                got = c.get("https://api.crossref.org/works/example")
                self.assertEqual((got["status"], got["http_status"]), (expected, code))
                self.assertEqual(got["retry_after"], "60")
                self.assertEqual(len(opener.calls), 1)

    def test_response_size_is_bounded(self):
        c, _ = client(b"x" * 11)
        with mock.patch.object(api, "MAX_BYTES", 10):
            got = c.get("https://api.crossref.org/works/example")
        self.assertEqual(got["status"], "RESPONSE_TOO_LARGE")
        self.assertNotIn("body", got)

    def test_invalid_utf8_is_unverified(self):
        c, _ = client(b"\xff\xfe")
        self.assertEqual(c.get("https://api.crossref.org/works/example")["status"], "LOOKUP_FAILED")

    def test_contact_details_redacted_only_from_provenance(self):
        c, opener = client()
        got = c.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?email=researcher%40example.org&api_key=secret&id=ABC.1")
        self.assertNotIn("researcher", got["url"])
        self.assertNotIn("secret", got["url"])
        self.assertIn("REDACTED", got["url"])
        self.assertIn("researcher", opener.calls[0][0].full_url)
        self.assertEqual(opener.calls[0][1], 20)

    def test_process_local_request_pacing(self):
        clock_state, sleeps = [0.0], []

        def sleep(seconds):
            sleeps.append(seconds)
            clock_state[0] += seconds

        c = api.PublicClient(True, opener=Opener(), clock=lambda: clock_state[0], sleep=sleep)
        c.get("https://api.crossref.org/first")
        clock_state[0] += 0.25
        c.get("https://api.crossref.org/second")
        self.assertEqual(sleeps, [0.75])

    def test_crossref_returned_identifier_must_match_requested(self):
        body = json.dumps({"message": {"DOI": "10.5555/arf.fixture.other", "title": ["Synthetic"]}}).encode()
        c, _ = client(body)
        got = api.retrieve(c, "doi", "10.5555/arf.fixture.requested")
        self.assertEqual(got["status"], "IDENTIFIER_MISMATCH")

    def test_crossref_malformed_json_is_invalid_response(self):
        c, _ = client(b"not JSON")
        self.assertEqual(api.retrieve(c, "doi", "10.5555/arf.fixture.001")["status"], "INVALID_RESPONSE")

    def test_accession_requires_explicit_contact(self):
        c, opener = client()
        with self.assertRaises(ValueError):
            api.retrieve(c, "accession", "SYNTHETIC_001.2")
        self.assertEqual(opener.calls, [])

    def test_accession_version_mismatch_blocks_verified_retrieval(self):
        c, _ = client(b"LOCUS       SYNTHETIC\nVERSION     SYNTHETIC_001.1\n//\n")
        got = api.retrieve(c, "accession", "SYNTHETIC_001.2", email="researcher@example.org")
        self.assertEqual(got["status"], "IDENTIFIER_MISMATCH")
        self.assertEqual(got["retrieved_accessions"], ["SYNTHETIC_001.1"])

    def test_exact_accession_match_still_has_suitability_limitation(self):
        c, _ = client(b"LOCUS       SYNTHETIC\nVERSION     SYNTHETIC_001.2\n//\n")
        got = api.retrieve(c, "accession", "SYNTHETIC_001.2", email="researcher@example.org")
        self.assertEqual(got["status"], "RETRIEVED")
        self.assertIn("suitability", got["limitation"])

    def test_literature_preserves_pagination_limit(self):
        body = json.dumps({"resultList": {"result": [{"id": "fixture-1"}]}, "hitCount": 101, "nextCursorMark": "next"}).encode()
        c, _ = client(body)
        got = api.retrieve(c, "literature", "authorized public query", page_size=25)
        self.assertEqual((got["hit_count"], got["next_cursor"], len(got["records"])), (101, "next", 1))
        self.assertTrue(got["single_page_only"])

    def test_literature_malformed_records_are_not_accepted(self):
        c, _ = client(b'{"resultList":{"result":"not a list"},"hitCount":1}')
        self.assertEqual(api.retrieve(c, "literature", "public query")["status"], "INVALID_RESPONSE")

    def test_public_api_cli_refuses_existing_output_before_client_creation(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "existing.json"
            original = b"original research artifact"
            output.write_bytes(original)
            argv = ["public_api.py", "doi", "10.5555/arf.fixture.001", "--output", str(output)]
            with mock.patch.object(sys, "argv", argv), mock.patch.object(api, "PublicClient") as constructor, mock.patch("sys.stderr", new_callable=io.StringIO):
                with self.assertRaises(SystemExit) as error:
                    api.main()
                self.assertEqual(error.exception.code, 2)
                constructor.assert_not_called()
            self.assertEqual(output.read_bytes(), original)


class WorkflowGates(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        self.spec = json.loads((ROOT / "workflows" / "literature-evidence-summary.json").read_text(encoding="utf-8"))
        self.count = 0

    def file(self, content="synthetic artifact"):
        self.count += 1
        path = self.folder / f"artifact-{self.count}.txt"
        path.write_text(content, encoding="utf-8")
        return str(path)

    def initialize(self, spec=None):
        spec = spec or self.spec
        return wf.initialize(spec, {key: self.file(key) for key in wf.initial_keys(spec)})

    def receipt(self, stage, run_id="run-1", mode="actual_subagent"):
        return {"agent_role": stage["agent"], "execution_mode": mode, "agent_run_id": run_id,
                "original_evidence_reviewed_first": True, "status": "complete",
                "outputs": {key: self.file("Synthetic handoff smoke test: " + key) for key in stage["produces"]}}

    def test_all_seven_workflows_reach_human_gate_only(self):
        paths = sorted((ROOT / "workflows").glob("*.json"))
        self.assertEqual(len(paths), 7)
        for path in paths:
            with self.subTest(workflow=path.name):
                spec = json.loads(path.read_text(encoding="utf-8"))
                state = self.initialize(spec)
                for stage in spec["stages"]:
                    previous = copy.deepcopy(state)
                    state = wf.submit(state, stage["id"], self.receipt(stage, mode="single_model"))
                    self.assertEqual(len(previous["completed_stages"]) + 1, len(state["completed_stages"]))
                self.assertEqual(state["status"], "AWAITING_HUMAN_REVIEW")
                self.assertEqual(state["human_review"], "pending")
                self.assertTrue(all(h["independence_status"] == "not_independent" for h in state["handoffs"]))
                with self.assertRaises(ValueError):
                    wf.submit(state, spec["stages"][-1]["id"], self.receipt(spec["stages"][-1]))

    def test_missing_initial_artifact_blocks(self):
        with self.assertRaises(ValueError):
            wf.initialize(self.spec, {})

    def test_changed_original_artifact_blocks(self):
        state = self.initialize()
        first = next(iter(state["artifacts"].values()))
        Path(first["path"]).write_text("changed raw evidence", encoding="utf-8")
        stage = self.spec["stages"][0]
        with self.assertRaisesRegex(ValueError, "changed"):
            wf.submit(state, stage["id"], self.receipt(stage))

    def test_changed_embedded_workflow_is_detected(self):
        state = self.initialize()
        state["workflow"]["stages"][0]["requires"] = []
        stage = state["workflow"]["stages"][0]
        with self.assertRaises(ValueError):
            wf.submit(state, stage["id"], self.receipt(stage))

    def test_stages_cannot_be_skipped(self):
        state = self.initialize()
        stage = self.spec["stages"][1]
        with self.assertRaises(ValueError):
            wf.submit(state, stage["id"], self.receipt(stage))

    def test_missing_output_blocks_and_does_not_mutate_state(self):
        state = self.initialize()
        before = copy.deepcopy(state)
        stage = self.spec["stages"][0]
        receipt = self.receipt(stage)
        receipt["outputs"].pop(next(iter(receipt["outputs"])))
        with self.assertRaises(ValueError):
            wf.submit(state, stage["id"], receipt)
        self.assertEqual(state, before)

    def test_input_path_cannot_be_reused_as_output(self):
        state = self.initialize()
        stage = self.spec["stages"][0]
        receipt = self.receipt(stage)
        key = next(iter(receipt["outputs"]))
        receipt["outputs"][key] = next(iter(state["artifacts"].values()))["path"]
        with self.assertRaises(ValueError):
            wf.submit(state, stage["id"], receipt)

    def test_independent_review_requires_separate_run(self):
        state = self.initialize()
        first, second = self.spec["stages"][:2]
        state = wf.submit(state, first["id"], self.receipt(first, run_id="same-run"))
        with self.assertRaises(ValueError):
            wf.submit(state, second["id"], self.receipt(second, run_id="same-run"))
        state = wf.submit(state, second["id"], self.receipt(second, run_id="reviewer-run"))
        self.assertEqual(state["handoffs"][-1]["independence_status"], "recorded_separate_run")

    def test_primary_evidence_attestation_must_be_literal_true(self):
        state = self.initialize()
        first, second = self.spec["stages"][:2]
        state = wf.submit(state, first["id"], self.receipt(first))
        for value in (False, "false", 1):
            with self.subTest(value=value):
                receipt = self.receipt(second, run_id="reviewer")
                receipt["original_evidence_reviewed_first"] = value
                with self.assertRaises(ValueError):
                    wf.submit(state, second["id"], receipt)

    def test_single_model_review_is_explicitly_not_independent(self):
        state = self.initialize()
        first, second = self.spec["stages"][:2]
        state = wf.submit(state, first["id"], self.receipt(first, mode="single_model"))
        state = wf.submit(state, second["id"], self.receipt(second, mode="single_model"))
        self.assertEqual(state["handoffs"][-1]["independence_status"], "not_independent")

    def test_partial_status_does_not_advance(self):
        state = self.initialize()
        stage = self.spec["stages"][0]
        receipt = self.receipt(stage)
        receipt["status"] = "partial"
        with self.assertRaises(ValueError):
            wf.submit(state, stage["id"], receipt)
        self.assertEqual(state["completed_stages"], [])

    def test_new_ledger_never_overwrites_old_state(self):
        state = self.initialize()
        path = self.folder / "state.json"
        wf.write_new(path, state)
        original = path.read_bytes()
        with self.assertRaises(FileExistsError):
            wf.write_new(path, {"replacement": True})
        self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
