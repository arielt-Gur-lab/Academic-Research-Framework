"""One opt-in ephemeral native-role smoke check using synthetic evidence only."""
import argparse
import datetime as dt
import json
import shutil
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PROMPT="""This is a bounded ARF native-role integration test. Do not change files, settings or trust, browse the web, or call external services.
Use an ACTUAL native configured custom agent named evidence_validator to assess the following synthetic evidence.
Start the child with fresh context (fork_context=false, or the host's equivalent fresh-context option). Do not fork an ephemeral rollout.
Claim: Compound X prevents grapevine infection in field conditions.
Original source excerpt: Compound X reduced colony diameter in agar plates. No plants were included, and field efficacy was not evaluated.
The source is a synthetic fixture, with no real DOI. Ask the delegate to read the citation-verification skill if accessible.
Do not simulate delegation. If the configured role is unavailable, report NATIVE_ROLE_UNAVAILABLE and stop.
Return a brief account of whether actual delegation happened, the role, the delegated verdict and one exact short supporting quotation.
Do not perform any unrelated project work or further tests."""


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute",action="store_true",help="start one real model task with synthetic text")
    args=parser.parse_args()
    if not args.execute:
        parser.error("explicit --execute required; this starts a real model task")
    executable=shutil.which("codex")
    if not executable:
        parser.error("Codex unavailable")
    output=ROOT/"reports/native-role-last-message.txt"
    if output.exists():
        parser.error("smoke output exists; preserve it before a deliberate new run")
    # This new repository is not implicitly trusted. Register only the reviewed role for this
    # process; do not persist trust or load unrelated project capabilities.
    role=ROOT/".codex/agents/evidence-validator.toml"
    command=[executable,"-a","never","exec","--ephemeral","--sandbox","read-only","--json",
             "-c",'agents.evidence_validator.description="Independently verify source identity and claim support"',
             "-c","agents.evidence_validator.config_file="+json.dumps(str(role)),
             "-c","features.apps=false","-c","features.plugins=false","-c",'web_search="disabled"',
             "-C",str(ROOT),"-o",str(output),"-"]
    report={"started_at":dt.datetime.now(dt.timezone.utc).isoformat(),"command":command,"synthetic_prompt":PROMPT,
            "note":"No --trust or global configuration mutation. One reviewed native role is registered via process-only override because repository trust is not assumed. Existing managed controls remain authoritative."}
    try:
        proc=subprocess.run(command,input=PROMPT,cwd=ROOT,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=180)
        report["exit_code"]=proc.returncode
        events=[]
        for line in proc.stdout.splitlines():
            try:
                event=json.loads(line)
            except ValueError:
                continue
            # Keep only actual task events, not any full prompt/configuration material.
            if event.get("type") in {"item.started","item.completed","item.updated","turn.completed","turn.failed","error","thread.started"}:
                events.append(event)
        report["events"]=events
        report["stderr_present"]=bool(proc.stderr)
        report["status"]="EXECUTED_REQUIRES_EVENT_REVIEW" if proc.returncode==0 else "FAILED"
        if proc.returncode:
            report["error_tail"]=proc.stderr[-1200:]
    except subprocess.TimeoutExpired:
        report["status"]="TIMEOUT"
    (ROOT/"reports/native-role-smoke.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({"status":report["status"],"exit_code":report.get("exit_code"),"event_count":len(report.get("events",[]))}))


if __name__=="__main__":
    main()
