"""Execute independent acceptance fixtures and retain actual outcomes.

Only deterministic cases run here. Free-text scientific reasoning cases remain
NOT TESTED until a separately recorded independent agent execution is scored.
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timezone
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
SPEC = importlib.util.spec_from_file_location("arf_benchmark_target", ROOT / "tools" / "arf.py")
arf = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(arf)
OPERATIONS = {"doi_lookup": "doi", "sample_ids": "sample-ids"}
PROSE_KEYS = {"must_not_claim", "must_not_coerce_to_number"}


def hash_bytes(value):
    return hashlib.sha256(value).hexdigest()


def check(checks, description, observed, expected):
    checks.append({"assertion": description, "expected": expected,
                   "observed": observed, "passed": observed == expected})


def git_state():
    state = {}
    for label, command in (("commit", ["git", "rev-parse", "HEAD"]),
                           ("status", ["git", "status", "--porcelain"])):
        proc = subprocess.run(command, cwd=ROOT, text=True, encoding="utf-8", capture_output=True)
        state[label] = proc.stdout.strip() if proc.returncode == 0 else None
        state[label + "_exit_code"] = proc.returncode
    return state


def run_case(case):
    record = {"id": case["id"], "category": case["category"], "mode": case["mode"]}
    if case["mode"] != "deterministic":
        record.update(grade="NOT TESTED", reason="Requires a separately executed and scored scientific reviewer; structured guards do not establish semantic reasoning.")
        return record
    checks, outputs = [], []
    before = time.perf_counter_ns()
    try:
        if case["category"] == "reproducibility":
            operation = case["input"]["operation"]
            data = copy.deepcopy(case["input"]["parameters"])
            original_bytes = arf.canonical(data)
            for _ in range(case["input"]["repetitions"]):
                outputs.append(arf.analyze(operation, data))
            check(checks, "actual repeated envelopes are identical", outputs[0] == outputs[1], True)
            check(checks, "input unchanged after repeated executions", arf.canonical(data), original_bytes)
            check(checks, "input hash identifies actual parameters", outputs[0]["input_sha256"], hash_bytes(original_bytes))
            check(checks, "parameters recorded exactly", outputs[0]["parameters"], case["input"]["parameters"])
            check(checks, "framework version recorded", outputs[0]["framework_version"], arf.VERSION)
            check(checks, "result hash identifies actual payload", outputs[0]["result_sha256"], hash_bytes(arf.canonical(outputs[0]["result"])))
            record["scientific_disposition"] = "REPRODUCIBLE" if all(item["passed"] for item in checks) else "DISCREPANCY"
        else:
            operation = OPERATIONS.get(case["category"], case["category"])
            data = copy.deepcopy(case["input"])
            original_bytes = arf.canonical(data)
            output = arf.analyze(operation, data)
            outputs.append(output)
            actual = output["result"]
            for key, expected in case["expected"].items():
                if key in PROSE_KEYS:
                    continue
                if key == "findings":
                    check(checks, "required findings are present", set(expected).issubset(actual.get("findings", [])), True)
                else:
                    check(checks, key, actual.get(key), expected)
            check(checks, "original structured input unchanged", arf.canonical(data), original_bytes)
            check(checks, "recorded input hash correct", output["input_sha256"], hash_bytes(original_bytes))
            if case["expected"].get("must_not_coerce_to_number"):
                check(checks, "all sample identifiers remain strings", all(type(v) is str for v in actual["sample_ids"]), True)
            if case["category"] == "doi_lookup":
                check(checks, "no fabrication verdict asserted", actual["status"] not in {"FABRICATED", "NONEXISTENT"}, True)
                if case["input"]["resolver_state"] == "timeout":
                    check(checks, "service failure not classified as absence", "DOI_NOT_FOUND" not in actual["findings"], True)
            if case["category"] == "frame":
                check(checks, "invalid complete CDS not accepted or repaired", actual["status"], "BLOCKED")
            record["scientific_disposition"] = actual["status"]
        record.update(grade="PASS" if all(item["passed"] for item in checks) else "FAIL",
                      operation=operation, checks=checks, actual_outputs=outputs)
    except Exception as error:
        record.update(grade="FAIL", error_type=type(error).__name__, error=str(error),
                      checks=checks, actual_outputs=outputs)
    record["elapsed_ns"] = time.perf_counter_ns() - before
    return record


def json_safe(value):
    if isinstance(value, bytes):
        return {"utf8": value.decode("utf-8"), "sha256": hash_bytes(value)}
    raise TypeError(type(value).__name__)


def main():
    fixture_path = ROOT / "fixtures" / "acceptance.json"
    fixture_bytes = fixture_path.read_bytes()
    fixtures = json.loads(fixture_bytes)
    executed_at = datetime.now(timezone.utc).isoformat()
    results = [run_case(case) for case in fixtures["cases"]]
    grades = {grade: sum(item["grade"] == grade for item in results)
              for grade in ("PASS", "FAIL", "PARTIAL", "NOT TESTED")}
    report = {"schema_version": "1.0.0", "executed_at_utc": executed_at,
              "framework_version": arf.VERSION, "python_version": platform.python_version(),
              "python_executable": sys.executable, "platform": platform.platform(),
              "command": [sys.executable, "benchmarks/run.py"], "git": git_state(),
              "fixture_sha256": hash_bytes(fixture_bytes),
              "tool_sha256": hash_bytes((ROOT / "tools" / "arf.py").read_bytes()),
              "runner_sha256": hash_bytes(Path(__file__).read_bytes()),
              "fixture_schema_version": fixtures["schema_version"], "counts": grades,
              "limits": ["No live DOI or accession calls were made.",
                         "Six behavioral cases require separate actual agent evaluation and are not inferred from guard outputs.",
                         "Deterministic prohibited outcomes are checked through disposition, preserved input and specified fields; arbitrary prose entailment is not scored.",
                         "No with/without-skill effectiveness comparison was performed."],
              "results": results}
    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)
    serialized = json.dumps(report, indent=2, ensure_ascii=False, default=json_safe) + "\n"
    (reports / "benchmark-results.json").write_text(serialized, encoding="utf-8")
    archive = reports / "benchmark-runs"
    archive.mkdir(exist_ok=True)
    archive_name = executed_at.replace(":", "-").replace("+", "_") + ".json"
    with (archive / archive_name).open("x", encoding="utf-8") as handle:
        handle.write(serialized)
    rows = ["# Scientific acceptance benchmark results", "",
            f"Executed: {executed_at}; ARF {arf.VERSION}; Python {platform.python_version()}.", "",
            "Counts: " + "; ".join(f"{key}: {value}" for key, value in grades.items()) + ".", "",
            "These are actual offline executions against independently authored synthetic fixtures. "
            "They do not establish performance on live research data or native agent execution.", "",
            "| Case | Mode | Grade | Scientific disposition or reason |", "|---|---|---|---|"]
    for item in results:
        reason = item.get("scientific_disposition", item.get("error", item.get("reason", "")))
        rows.append(f"| {item['id']} | {item['mode']} | {item['grade']} | {reason} |")
    rows += ["", "The JSON report retains input/result hashes, actual outputs, assertions, timing, tool hash, "
             "runtime and Git state. Prior execution snapshots are retained in `reports/benchmark-runs/`.", "",
             "Behavioral cases remain NOT TESTED in this deterministic runner even if another report later "
             "records an agent evaluation; consult that separate report for its actual evidence.", "",
             "No live API verification, wet-lab assay validation or with/without-skill comparison was performed.", ""]
    (reports / "benchmark-results.md").write_text("\n".join(rows), encoding="utf-8")
    print(json.dumps({"counts": grades, "report": str(reports / "benchmark-results.json")}, indent=2))
    return 1 if grades["FAIL"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
