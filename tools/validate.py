"""Validate structural integrity and generated-source consistency; no scientific success inference."""
from __future__ import annotations

import json
import re
import tomllib
import zipfile
from pathlib import Path

from export import ROOT, VERSION, frontmatter, read, sha, source_manifest
from content_contract import CONTRACT, validate_contracts


def validate():
    problems=[]
    def check(condition,message):
        if not condition:
            problems.append(message)
    skills={}
    for path in sorted((ROOT/".agents/skills").glob("*/SKILL.md")):
        try:
            meta,body=frontmatter(read(path))
            name=meta.get("name","")
            check(bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*",name)) and len(name)<=64,f"invalid name {path}")
            check(name==path.parent.name,f"directory mismatch {name}")
            check(0<len(meta.get("description",""))<=1024,f"missing/long description {name}")
            check(meta.get("metadata",{}).get("version")==VERSION,f"version mismatch {name}")
            check(meta.get("metadata",{}).get("priority") in {"P0","P1","P2","P3"},f"priority {name}")
            for heading in ("Required inputs","Method","Expected outputs","Verification and tools","Failure and escalation","Limitations","Test cases"):
                check("## "+heading in body,f"missing {heading}: {name}")
            skills[name]=path
        except (ValueError,KeyError,TypeError) as exc:
            problems.append(f"invalid skill {path}: {exc}")
    check(len(skills)==52,f"expected 52 skills, found {len(skills)}")
    registry=json.loads(read(ROOT/"registry/skills.json"))
    check({s["name"] for s in registry["skills"]}==set(skills),"skill registry coverage mismatch")
    agents=json.loads(read(ROOT/"registry/agents.json"))["agents"]
    check(len(agents)==13,"expected 13 agents")
    check({path.relative_to(ROOT).as_posix() for path in (ROOT/".codex/agents").glob("*.toml")}=={a["native_config"] for a in agents},"unexpected native role files")
    for agent in agents:
        check(set(agent["skills"])<=skills.keys(),f"unknown skills for {agent['name']}")
        config=tomllib.loads(read(ROOT/agent["native_config"]))
        check(set(config)=={"name","description","developer_instructions"},f"unexpected native role fields: {agent['name']}")
        check(config["developer_instructions"]==read(ROOT/agent["source"]),f"stale native role {agent['name']}")
    roles={agent["name"] for agent in agents}
    flows=list((ROOT/"workflows").glob("*.json"))
    check(len(flows)==8,"expected eight workflows")
    for path in flows:
        spec=json.loads(read(path))
        check(spec.get("content_contract")==CONTRACT,f"missing content contract {path.name}")
        try:
            validate_contracts(spec)
        except (ValueError, TypeError, KeyError) as exc:
            problems.append(f"invalid content contract {path.name}: {exc}")
        reporting=spec.get("reporting",{})
        check(reporting.get("skill")=="interactive-scientific-reporting",f"missing reporting skill {path.name}")
        check(reporting.get("integration_stage") in {s["id"] for s in spec["stages"]},f"invalid report integration stage {path.name}")
        check(reporting.get("preserve_existing_artifact_contracts") is True,f"report contract must preserve native artifacts {path.name}")
        check(spec.get("human_review_required") is True,f"human gate absent {path.name}")
        stage_ids,outputs=set(),set()
        for stage in spec["stages"]:
            check(stage["id"] not in stage_ids,f"duplicate stage {path.name}")
            stage_ids.add(stage["id"])
            check(stage["agent"] in roles,f"unknown role {path.name}")
            check(set(stage["skills"])<=skills.keys(),f"unknown workflow skill {path.name}")
            check(bool(stage["requires"]) and bool(stage["produces"]),f"empty handoff {path.name}")
            check(not outputs.intersection(stage["produces"]),f"reused output names {path.name}")
            outputs.update(stage["produces"])
    manifest=json.loads(read(ROOT/"exports/chatgpt/MANIFEST.json"))
    expected_chat={"CHATGPT_PROJECT_INSTRUCTIONS.md","CHATGPT_SKILL_INDEX.md","CHATGPT_CORE_SKILLS.md",
                   "CHATGPT_AGENT_REGISTRY.md","CHATGPT_USAGE_EXAMPLES.md","CHATGPT_COMPATIBILITY.md","MANIFEST.json"}
    check({p.name for p in (ROOT/"exports/chatgpt").iterdir()}==expected_chat,"unexpected ChatGPT export members")
    check({p.name for p in (ROOT/"exports/claude").iterdir()}=={n.replace("CHATGPT_","CLAUDE_") for n in expected_chat},"unexpected Claude export members")
    check(json.loads(read(ROOT/"exports/claude/MANIFEST.json"))==manifest,"Claude manifest differs")
    check({p.parent.name for p in (ROOT/".claude/skills").glob("*/SKILL.md")}==set(skills),"Claude skill coverage mismatch")
    check({p.stem for p in (ROOT/".claude/agents").glob("*.md")}=={a["name"].replace("_","-") for a in agents},"Claude agent coverage mismatch")
    for name,path in skills.items():
        check(read(ROOT/".claude/skills"/name/"SKILL.md")==read(path),f"stale Claude skill: {name}")
        check(read(path) in read(ROOT/"exports/claude/CLAUDE_CORE_SKILLS.md"),f"missing Claude portable skill: {name}")
    current=source_manifest()
    check(manifest["canonical_sha256"]==current["canonical_sha256"],"stale exports: run tools/export.py")
    check(manifest["source_files"]==current["source_files"],"export source hashes differ")
    for path,digest in manifest["generated_files"].items():
        check(sha((ROOT/path).read_bytes())==digest,f"generated file modified: {path}")
    core=read(ROOT/"exports/chatgpt/CHATGPT_CORE_SKILLS.md")
    for path in skills.values():
        check(read(path) in core,f"skill body missing from portable export: {path.parent.name}")
    for path in (ROOT/"references").glob("*.md"):
        check(read(path) in core,f"shared reference missing from portable export: {path.name}")
    package=ROOT/"plugins/academic-research-framework"
    plugin=json.loads(read(package/"plugin.json"))
    check(plugin.get("$schema")=="https://agent-plugins.org/schemas/1.0.0/plugin.schema.json","plugin schema mismatch")
    check(plugin.get("version")==VERSION,"plugin version mismatch")
    for name,path in skills.items():
        check(read(package/"skills"/name/"SKILL.md")==read(path),f"stale packaged skill: {name}")
    check(len(list((package/"skills").glob("*/SKILL.md")))==52,"stale/extra packaged skills")
    package_members={path.relative_to(package).as_posix():path for path in package.rglob("*") if path.is_file()}
    check(set(package_members)==set(manifest["package_files"]),"unexpected/missing packaged files")
    for name,digest in manifest["package_files"].items():
        check(name in package_members and sha(package_members[name].read_bytes())==digest,f"stale/corrupt package file: {name}")
    for host in ("chatgpt", "claude", "plugin"):
        archive=ROOT/"exports"/f"{host}-arf-{VERSION}.zip"
        check(archive.is_file(),f"missing current archive: {archive.name}")
        if not archive.is_file():
            continue
        with zipfile.ZipFile(archive) as handle:
            check(handle.testzip() is None,f"invalid zip {archive.name}")
            check(all(not Path(name).is_absolute() and ".." not in Path(name).parts for name in handle.namelist()),"unsafe archive member")
            directory=package if archive.name.startswith("plugin-") else ROOT/("exports/claude" if archive.name.startswith("claude-") else "exports/chatgpt")
            expected={path.relative_to(directory).as_posix():path for path in directory.rglob("*") if path.is_file() and "__pycache__" not in path.parts}
            check(set(handle.namelist())==set(expected) and len(handle.namelist())==len(expected),f"zip member mismatch: {archive.name}")
            for name in set(handle.namelist()) & set(expected):
                check(handle.read(name)==expected[name].read_bytes(),f"zip payload mismatch: {archive.name}/{name}")
    return {"status":"PASS" if not problems else "FAIL","skills":len(skills),"agents":len(agents),"workflows":len(flows),
            "problems":problems,"scope":"Structural/source consistency only. Scientific execution is reported separately."}


if __name__=="__main__":
    try:
        report=validate()
    except (OSError,ValueError,KeyError,TypeError) as exc:
        report={"status":"FAIL","problems":[str(exc)]}
    print(json.dumps(report,indent=2))
    raise SystemExit(0 if report["status"]=="PASS" else 1)
