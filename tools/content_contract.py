"""Versioned artifact audiences and machine handoff validation (stdlib only)."""
from pathlib import Path

from arf import canonical, load_json

SCHEMA = "arf-handoff-data/1"
CONTRACT = "arf-content-contract/1"


def validate_contracts(spec):
    if "content_contract" not in spec:
        return  # Historical ledgers remain readable under their original contract.
    if spec["content_contract"] != CONTRACT:
        raise ValueError("unsupported content contract version")
    for stage in spec["stages"]:
        contracts = stage.get("output_contracts", {})
        if not isinstance(contracts, dict) or set(contracts) != set(stage["produces"]):
            raise ValueError("output contracts must cover exactly the produced artifacts")
        for contract in contracts.values():
            if not isinstance(contract, dict):
                raise ValueError("each output contract must be an object")
            audience, encoding = contract.get("audience"), contract.get("encoding")
            if (audience, encoding) not in {("machine", "json"), ("machine", "native"), ("human", "markdown")}:
                raise ValueError("unsupported artifact audience/encoding")
            if encoding == "json" and contract.get("schema") != SCHEMA:
                raise ValueError("machine JSON output requires a supported schema")


def validate_record(value, artifact_id):
    if not isinstance(value, dict) or value.get("schema") != SCHEMA:
        raise ValueError("machine output requires arf-handoff-data/1, not prose or report JSON")
    if value.get("audience") != "machine" or value.get("artifact_id") != artifact_id:
        raise ValueError("machine audience or artifact identity mismatch")
    if value.get("status") not in {"PASS", "FAIL", "PARTIAL", "NOT TESTED", "UNAVAILABLE", "UNVERIFIED"}:
        raise ValueError("explicit evidence status required")
    if value.get("human_review") != "pending":
        raise ValueError("handoff cannot certify human scientific approval")
    if not isinstance(value.get("data"), dict) or not value["data"]:
        raise ValueError("machine record requires nonempty domain data")
    if not isinstance(value.get("provenance"), dict) or not value["provenance"]:
        raise ValueError("machine record requires explicit provenance or access limitations")
    for key in ("limitations", "contradictions"):
        if not isinstance(value.get(key), list) or any(not isinstance(x, str) for x in value[key]):
            raise ValueError(f"{key} must be a string array")
    canonical(value)  # Reject NaN/Infinity, including nested domain values.


def validate_output(path, artifact_id, contract):
    path = Path(path)
    if contract["encoding"] == "json":
        validate_record(load_json(path.read_bytes()), artifact_id)
    elif contract["encoding"] == "markdown":
        text = path.read_text(encoding="utf-8-sig").strip()
        try:
            serialized = isinstance(load_json(text), (dict, list))
        except ValueError:
            serialized = False
        if not text or serialized or text.lower().startswith(("```json", "<!doctype", "<html")):
            raise ValueError("human Markdown artifact must contain readable narrative, not a serialized payload")
    # Native files are hashed by the ledger. Domain validators remain responsible
    # for FASTA, images, archives, etc.; byte existence is not format validation.
