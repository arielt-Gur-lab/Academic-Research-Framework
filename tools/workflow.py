"""File-based workflow handoff ledger; does not call or simulate agents."""
from __future__ import annotations

import argparse
import copy
import json
import os
from pathlib import Path

from arf import VERSION, canonical, digest, load_json
from content_contract import validate_contracts, validate_output


def artifact(path):
    path = Path(path).resolve()
    content = path.read_bytes()
    if not content.strip():
        raise ValueError(f"empty artifact: {path}")
    return {"path":str(path),"sha256":digest(content)}


def initial_keys(spec):
    produced, initial = set(), set()
    for stage in spec["stages"]:
        initial.update(set(stage["requires"])-produced)
        produced.update(stage["produces"])
    return initial


def initialize(spec, inputs):
    validate_contracts(spec)
    required = initial_keys(spec)
    missing = required-inputs.keys()
    if missing:
        raise ValueError("missing initial artifacts: "+", ".join(sorted(missing)))
    return {"framework_version":VERSION,"workflow":spec,"workflow_sha256":digest(canonical(spec)),
            "artifacts":{key:artifact(value) for key,value in inputs.items()},"completed_stages":[],
            "handoffs":[],"status":"IN_PROGRESS","human_review":"pending"}


def verify_artifacts(state):
    if digest(canonical(state["workflow"])) != state.get("workflow_sha256"):
        raise ValueError("workflow definition changed after initialization")
    for key, item in state["artifacts"].items():
        if artifact(item["path"])["sha256"] != item["sha256"]:
            raise ValueError(f"artifact changed after registration: {key}")


def submit(state, stage_id, receipt):
    state = copy.deepcopy(state)
    verify_artifacts(state)
    validate_contracts(state["workflow"])
    stages = state["workflow"]["stages"]
    if len(state["completed_stages"]) >= len(stages):
        raise ValueError("all stages already complete; human scientific review remains pending")
    stage = stages[len(state["completed_stages"])]
    if stage_id != stage["id"]:
        raise ValueError(f"next required stage is {stage['id']}")
    if not set(stage["requires"]) <= state["artifacts"].keys():
        raise ValueError("missing stage inputs")
    if receipt.get("agent_role") != stage["agent"]:
        raise ValueError("receipt agent_role does not match assigned role")
    mode = receipt.get("execution_mode")
    if mode not in {"actual_subagent","single_model"}:
        raise ValueError("execution_mode must explicitly distinguish actual_subagent and single_model")
    run_id = receipt.get("agent_run_id")
    if mode == "actual_subagent" and not run_id:
        raise ValueError("actual subagent requires recorded host agent_run_id")
    if stage["independent_review"]:
        if receipt.get("original_evidence_reviewed_first") is not True:
            raise ValueError("review must attest primary evidence was reviewed before prior conclusions")
        if mode == "actual_subagent" and run_id in {r.get("agent_run_id") for r in state["handoffs"]}:
            raise ValueError("independent reviewer must have a separate recorded execution")
    if receipt.get("status") != "complete":
        raise ValueError("blocked or partial work cannot advance completion; retain failure report separately")
    outputs = receipt.get("outputs", {})
    if set(outputs) != set(stage["produces"]):
        raise ValueError("receipt must provide exactly the stage's expected artifacts")
    old_paths = {Path(value["path"]).resolve() for value in state["artifacts"].values()}
    new_artifacts = {key:artifact(value) for key,value in outputs.items()}
    if any(Path(value["path"]).resolve() in old_paths for value in new_artifacts.values()):
        raise ValueError("outputs must not reuse input artifact paths")
    if len({item["path"] for item in new_artifacts.values()}) != len(new_artifacts):
        raise ValueError("each output artifact requires its own path")
    if any(key in state["artifacts"] for key in outputs):
        raise ValueError("artifact names are immutable; use new output identifiers")
    presentation_hashes = {}
    if "content_contract" in state["workflow"]:
        contracts = stage["output_contracts"]
        for key, path in outputs.items():
            validate_output(path, key, contracts[key])
            new_artifacts[key]["content_contract"] = contracts[key]
        human = {key for key, c in contracts.items() if c["audience"] == "human"}
        sources = receipt.get("presentation_sources", {})
        if not isinstance(sources, dict) or set(sources) != human:
            raise ValueError("presentation_sources must identify exactly the human outputs")
        eligible = set(stage["requires"]) | {key for key, c in contracts.items() if c["audience"] == "machine"}
        available = {**state["artifacts"], **new_artifacts}
        for key, ids in sources.items():
            if not isinstance(ids, list) or not ids or any(not isinstance(x, str) for x in ids) or not set(ids) <= eligible:
                raise ValueError("human presentation requires valid source artifact IDs")
            presentation_hashes[key] = {source: available[source]["sha256"] for source in ids}
    state["artifacts"].update(new_artifacts)
    state["completed_stages"].append(stage_id)
    state["handoffs"].append({**receipt,"stage_id":stage_id,
                              "presentation_source_hashes":presentation_hashes,
                              "input_hashes":{key:state["artifacts"][key]["sha256"] for key in stage["requires"]},
                              "independence_status":"recorded_separate_run" if mode=="actual_subagent" else "not_independent",
                              "record_limit":"Caller-supplied host run ID/attestation; ledger does not authenticate model execution or scientific correctness"})
    if len(state["completed_stages"])==len(stages):
        state["status"]="AWAITING_HUMAN_REVIEW"
    return state


def write_new(path, state):
    with Path(path).open("x",encoding="utf-8",newline="\n") as handle:
        json.dump(state,handle,indent=2,ensure_ascii=False)
        handle.write("\n")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    init=sub.add_parser("init")
    init.add_argument("workflow",type=Path)
    init.add_argument("inputs",type=Path,help="JSON artifact_name -> file path mapping")
    init.add_argument("output",type=Path)
    advance=sub.add_parser("submit")
    advance.add_argument("state",type=Path)
    advance.add_argument("stage_id")
    advance.add_argument("receipt",type=Path)
    advance.add_argument("output",type=Path,help="new state version; prior ledger never overwritten")
    inspect=sub.add_parser("status")
    inspect.add_argument("state",type=Path)
    args=p.parse_args()
    try:
        if args.command=="init":
            state=initialize(load_json(args.workflow.read_bytes()),load_json(args.inputs.read_bytes()))
            write_new(args.output,state)
        elif args.command=="submit":
            state=submit(load_json(args.state.read_bytes()),args.stage_id,load_json(args.receipt.read_bytes()))
            write_new(args.output,state)
        else:
            state=load_json(args.state.read_bytes())
            verify_artifacts(state)
        print(json.dumps({"status":state["status"],"completed_stages":state["completed_stages"],"human_review":state["human_review"]}))
    except (ValueError,KeyError,TypeError,OSError) as exc:
        p.error(str(exc))


if __name__=="__main__":
    main()
