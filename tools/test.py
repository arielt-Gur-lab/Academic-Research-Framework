"""Run the stdlib suite and record actual counts, logs and source hashes."""
import datetime as dt
import hashlib
import io
import json
import platform
import sys
import time
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def main():
    started=dt.datetime.now(dt.timezone.utc).isoformat()
    start=time.perf_counter()
    stream=io.StringIO()
    suite=unittest.defaultTestLoader.discover(str(ROOT/"tests"))
    outcome=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
    text=stream.getvalue()
    reports=ROOT/"reports"
    reports.mkdir(exist_ok=True)
    (reports/"unit-test-results.txt").write_text(text,encoding="utf-8",newline="\n")
    (reports/"unit-test-final-results.txt").write_text(text,encoding="utf-8",newline="\n")
    previous_path=reports/"release-test-results.json"
    previous=json.loads(previous_path.read_text(encoding="utf-8")) if previous_path.exists() else {}
    paths=sorted([*(ROOT/"tools").glob("*.py"),*(ROOT/"tests").glob("*.py")])
    report={"executed_at_utc":started,"completed_at_utc":dt.datetime.now(dt.timezone.utc).isoformat(),
            "framework_version":(ROOT/"VERSION").read_text().strip(),"python_version":platform.python_version(),
            "python_executable":sys.executable,"execution":"python tools/test.py; unittest discovery",
            "elapsed_seconds":time.perf_counter()-start,"suite_status":"PASS" if outcome.wasSuccessful() else "FAIL",
            "counts":{"test_methods":outcome.testsRun,
                      "PASS":outcome.testsRun-len(outcome.failures)-len(outcome.errors)-len(outcome.skipped)-len(outcome.expectedFailures)-len(outcome.unexpectedSuccesses),
                      "FAIL":len(outcome.failures),"ERROR":len(outcome.errors),"NOT TESTED":len(outcome.skipped),
                      "expected_failures":len(outcome.expectedFailures),"unexpected_successes":len(outcome.unexpectedSuccesses)},
            "skipped":[{"test":str(test),"reason":reason} for test,reason in outcome.skipped],
            "failures":[{"test":str(test),"traceback":detail} for test,detail in outcome.failures],
            "errors":[{"test":str(test),"traceback":detail} for test,detail in outcome.errors],
            "source_hashes":{p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
            "limits":previous.get("limits",[]),"history":previous.get("history",{})}
    previous_path.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8",newline="\n")
    print(json.dumps({"suite_status":report["suite_status"],"counts":report["counts"],"report":"reports/release-test-results.json"},indent=2))
    return 0 if outcome.wasSuccessful() else 1


if __name__=="__main__":
    raise SystemExit(main())
