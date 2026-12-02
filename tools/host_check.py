"""Read-only Codex discovery checks; never save full personal prompt/configuration context."""
import datetime as dt
import json
import shutil
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def main():
    executable=shutil.which("codex")
    if not executable:
        raise SystemExit("Codex is not on PATH")
    report={"checked_at":dt.datetime.now(dt.timezone.utc).isoformat(),"checks":[],
            "limitations":["Discovery is not scientific execution or authenticated ChatGPT installation.",
                           "Full model-visible prompt is inspected in memory and never persisted."]}
    for label,args in (("version",["--version"]),
                       ("prompt_discovery",["-C",str(ROOT),"debug","prompt-input","List available ARF skills and agent names."]),
                       ("marketplace_discovery",["-C",str(ROOT),"plugin","list","--marketplace","arf-local","--available","--json"])):
        try:
            proc=subprocess.run([executable,*args],cwd=ROOT,capture_output=True,text=True,encoding="utf-8",errors="replace",timeout=60)
            check={"name":label,"exit_code":proc.returncode,"warning_present":bool(proc.stderr.strip())}
            if label=="version":
                check["version"]=proc.stdout.strip()
            elif label=="prompt_discovery":
                skills=json.loads((ROOT/"registry/skills.json").read_text())["skills"]
                agents=json.loads((ROOT/"registry/agents.json").read_text())["agents"]
                check["skills_found"]=[s["name"] for s in skills if s["name"] in proc.stdout]
                check["skills_missing"]=[s["name"] for s in skills if s["name"] not in proc.stdout]
                check["agents_found"]=[a["name"] for a in agents if a["name"] in proc.stdout]
                check["agents_missing"]=[a["name"] for a in agents if a["name"] not in proc.stdout]
                check["repository_guidance_found"]="Scientific invariants" in proc.stdout
            else:
                check["arf_package_found"]="academic-research-framework" in proc.stdout
                check["arf_marketplace_found"]="arf-local" in proc.stdout
            report["checks"].append(check)
        except subprocess.TimeoutExpired:
            report["checks"].append({"name":label,"status":"TIMEOUT"})
    (ROOT/"reports/host-discovery.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))


if __name__=="__main__":
    main()
