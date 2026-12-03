"""ARF's offline, deterministic scientific guards. Not a biological inference engine."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import re
import statistics as stats
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
IUPAC = {"A": "A", "C": "C", "G": "G", "T": "T", "R": "AG", "Y": "CT",
         "S": "CG", "W": "AT", "K": "GT", "M": "AC", "B": "CGT", "D": "AGT",
         "H": "ACT", "V": "ACG", "N": "ACGT"}
COMPLEMENT = str.maketrans("ACGTRYSWKMBDHVN", "TGCAYRSWMKVHDBN")
BASES = "TCAG"
AMINO = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODONS = {a+b+c: aa for (a, b, c), aa in zip(
    ((a,b,c) for a in BASES for b in BASES for c in BASES), AMINO)}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load_json(raw):
    def unique_pairs(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise ValueError(f"duplicate JSON key: {key}")
            value[key] = item
        return value
    return json.loads(raw, object_pairs_hook=unique_pairs)


def result(status, findings=(), **fields):
    return {"status": status, "findings": list(findings), **fields}


def require_string(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be a nonempty string; identifiers are never coerced")
    return value


def integer(value, name, minimum=1):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return value


def dna(value):
    require_string(value, "sequence")
    s = value.upper()
    if set(s) - IUPAC.keys():
        raise ValueError("sequence contains invalid DNA symbols or whitespace")
    return s


def revcomp(sequence):
    return dna(sequence).translate(COMPLEMENT)[::-1]


def fasta(data):
    text = require_string(data.get("fasta"), "fasta")
    records, current, problems = [], None, []
    for line_number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            header = line[1:]
            identifier = header.split()[0] if header.split() else ""
            if not identifier:
                problems.append("EMPTY_FASTA_IDENTIFIER")
            current = {"id": identifier, "header": header, "sequence": ""}
            records.append(current)
        elif current is None:
            problems.append("SEQUENCE_BEFORE_HEADER")
        else:
            # Keep internal whitespace as invalid rather than silently stripping it.
            current["sequence"] += line
    ids = [r["id"] for r in records]
    if len(ids) != len(set(ids)):
        problems.append("DUPLICATE_IDENTIFIER")
    if not records or any(not r["sequence"] for r in records):
        problems.append("EMPTY_SEQUENCE")
    seqs = [r["sequence"] for r in records]
    invalid = sorted({b for s in seqs for b in s.upper() if b not in IUPAC})
    invalid_count = sum(b not in IUPAC for s in seqs for b in s.upper())
    ambiguous = sum(b in IUPAC and b not in "ACGT" for s in seqs for b in s.upper())
    if invalid:
        problems.append("INVALID_DNA_SYMBOL")
    return result("INVALID" if problems else "VALID_WITH_AMBIGUITY" if ambiguous else "VALID",
                  problems, records=records, sample_ids=ids, sequences=seqs,
                  lengths=list(map(len, seqs)), invalid_symbols=invalid,
                  invalid_base_count=invalid_count, ambiguous_base_count=ambiguous,
                  transformations="line wrapping removed; sequence case and full headers preserved")


def coding_region(data, sequence_key="sequence"):
    sequence = dna(data[sequence_key])
    if data.get("strand") != "+":
        raise ValueError("only explicitly plus-strand contiguous CDS is supported; do not relabel minus-strand coordinates")
    if type(data.get("genetic_code")) is not int or data.get("genetic_code") != 1:
        raise ValueError("only explicitly selected standard genetic code 1 is supported")
    start = integer(data.get("cds_start"), "cds_start")
    end = integer(data.get("cds_end", len(sequence)), "cds_end")
    if not 1 <= start <= end <= len(sequence):
        raise ValueError("CDS coordinates outside sequence")
    return sequence, start, end, sequence[start-1:end]


def frame(data):
    _, start, end, cds = coding_region(data)
    findings = []
    if len(cds) % 3:
        findings.append("CDS_LENGTH_NOT_MULTIPLE_OF_THREE")
    peptide = "".join(CODONS.get(cds[i:i+3], "X") for i in range(0, len(cds)-2, 3))
    if "X" in peptide:
        findings.append("AMBIGUOUS_CODON")
    if "*" in peptide[:-1]:
        findings.append("INTERNAL_STOP_CODON")
    if data.get("require_start_stop"):
        if cds[:3] != "ATG":
            findings.append("EXPECTED_START_CODON_MISSING")
        if not peptide.endswith("*"):
            findings.append("TERMINAL_STOP_MISSING")
    return result("BLOCKED" if findings else "VALID", findings, translation=peptide,
                  cds_start=start, cds_end=end, genetic_code=1,
                  limitation="Arithmetic checks cannot establish the correct biological frame; CDS annotation required. No bases trimmed.")


def variant(data):
    require_string(data.get("reference_id"), "reference_id")
    sample = require_string(data.get("sample_id"), "sample_id")
    sequence, start, end, cds = coding_region(data, "reference_sequence")
    pos = integer(data.get("position"), "position")
    ref, alt = dna(data["reference_allele"]), dna(data["alternate_allele"])
    if len(ref) != 1 or len(alt) != 1:
        return result("BLOCKED", ["ONLY_SINGLE_NUCLEOTIDE_SUBSTITUTIONS_SUPPORTED"])
    if pos > len(sequence):
        return result("BLOCKED", ["POSITION_OUT_OF_RANGE"])
    if sequence[pos-1] != ref:
        return result("BLOCKED", ["REFERENCE_ALLELE_MISMATCH"])
    if not start <= pos <= end:
        return result("BLOCKED", ["OUTSIDE_ANNOTATED_CDS"])
    if len(cds) % 3:
        return result("BLOCKED", ["CDS_LENGTH_NOT_MULTIPLE_OF_THREE"])
    offset = pos-start
    codon_start = (offset//3)*3
    original = cds[codon_start:codon_start+3]
    changed = original[:offset%3] + alt + original[offset%3+1:]
    if original not in CODONS or changed not in CODONS:
        return result("UNRESOLVED", ["AMBIGUOUS_CODON"], sample_id=sample,
                      reference_codon=original, alternate_codon=changed)
    if any(CODONS.get(cds[i:i+3]) == "*" for i in range(0, len(cds)-3, 3)):
        return result("BLOCKED", ["INTERNAL_STOP_IN_REFERENCE_CDS"])
    a, b = CODONS[original], CODONS[changed]
    consequence = ("no_change" if ref == alt else "synonymous" if a == b else
                   "stop_gained" if b == "*" else "stop_lost" if a == "*" else "missense")
    return result("VALID", consequence=consequence, codon_number=offset//3+1,
                  reference_codon=original, alternate_codon=changed,
                  reference_amino_acid=a, alternate_amino_acid=b, sample_id=sample,
                  reference_id=data["reference_id"], reference_sha256=digest(sequence.encode()),
                  position=pos, cds_start=start, cds_end=end, strand="+", genetic_code=1,
                  coordinates="1-based inclusive on supplied reference",
                  limitation="Consequence only; no phenotype, resistance or pathogenicity inference. Contiguous CDS and SNVs only.")


def reference(data):
    findings = []
    requested, retrieved = data.get("requested_accession"), data.get("retrieved_accession")
    accession = data.get("reference_accession", requested)
    if not isinstance(accession, str) or not accession:
        findings.append("MISSING_REFERENCE_ACCESSION")
    if requested is not None and retrieved != requested:
        findings.append("ACCESSION_VERSION_MISMATCH")
    if accession and not re.search(r"\.\d+$", accession):
        findings.append("REFERENCE_VERSION_MISSING")
    if data.get("expected_sequence_sha256") and data.get("sequence"):
        if digest(data["sequence"].encode()) != data["expected_sequence_sha256"]:
            findings.append("REFERENCE_SEQUENCE_HASH_MISMATCH")
    return result("BLOCKED" if findings else "CONSISTENT", findings,
                  reference_accession=accession,
                  limitation="Local consistency only, not live accession existence or biological suitability validation")


def sample_ids(data):
    text = require_string(data.get("csv"), "csv")
    column = data.get("identifier_column", "sample_id")
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames or column not in reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
        raise ValueError("missing identifier column or duplicate column names")
    rows = list(reader)
    if any(None in row or any(v is None for v in row.values()) for row in rows):
        raise ValueError("ragged CSV rows")
    ids = [row[column] for row in rows]
    findings = []
    if not ids or any(not value or not value.strip() for value in ids):
        findings.append("MISSING_SAMPLE_ID")
    if len(ids) != len(set(ids)):
        findings.append("DUPLICATE_SAMPLE_ID")
    if any(value != value.strip() for value in ids):
        findings.append("IDENTIFIER_WHITESPACE")
    return result("INVALID" if findings else "VALID", findings,
                  sample_ids=ids, unique_count=len(set(ids)), rows=rows)


def normalize_doi(value):
    value = require_string(value, "doi").strip()
    value = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", value, flags=re.I)
    if not re.fullmatch(r"10\.\d{4,9}/[^\s]+", value):
        raise ValueError("DOI syntax invalid; do not invent or silently strip ambiguous trailing punctuation")
    return value.lower()


def normalized_title(title):
    return " ".join(re.findall(r"\w+", title.casefold()))


def doi(data):
    identifier = normalize_doi(data["doi"])
    state = data.get("resolver_state", "not_queried")
    if state not in {"success", "successful_lookup_no_record"}:
        return result("UNVERIFIED", ["LOOKUP_FAILED"], doi=identifier, resolver_state=state)
    record = data.get("registry_fixture", {}).get(identifier)
    if not record:
        return result("UNVERIFIED", ["DOI_NOT_FOUND"], doi=identifier,
                      limitation="Absence from this registry/fixture is not proof of fabrication or worldwide nonexistence")
    findings = []
    if data.get("claimed_title") and normalized_title(data["claimed_title"]) != normalized_title(record.get("title", "")):
        findings.append("TITLE_MISMATCH")
    if data.get("claimed_year") is not None and data["claimed_year"] != record.get("year"):
        findings.append("YEAR_MISMATCH")
    if data.get("claimed_authors") is not None and data["claimed_authors"] != record.get("authors"):
        findings.append("AUTHORS_REQUIRE_REVIEW")
    compared = any(data.get(key) is not None for key in ("claimed_title", "claimed_year", "claimed_authors"))
    return result("MISMATCH" if findings else "METADATA_MATCH" if compared else "RECORD_FOUND", findings, doi=identifier,
                  record=record, source_kind=data.get("source_kind", "offline_fixture"),
                  limitation="Metadata match is not a claim-support verdict; strict differences require review")


def evidence(data):
    """Check evidence ledger completeness and quotation fidelity, never semantic entailment."""
    findings = []
    claims = data.get("claims", [])
    sources = data.get("sources", {})
    checks = []
    if not claims:
        raise ValueError("at least one claim required")
    seen = set()
    for claim in claims:
        cid = require_string(claim.get("claim_id"), "claim_id")
        require_string(claim.get("claim"), "claim")
        problems = []
        if cid in seen:
            problems.append("DUPLICATE_CLAIM_ID")
        seen.add(cid)
        source = sources.get(claim.get("source_id"))
        if not source:
            problems.append("SOURCE_MISSING")
        else:
            quote = claim.get("quotation", "")
            if not quote:
                problems.append("QUOTATION_MISSING")
            elif quote not in source.get("text", ""):
                problems.append("QUOTATION_NOT_FOUND")
            if not claim.get("locator"):
                problems.append("LOCATOR_MISSING")
            if not source.get("access_level"):
                problems.append("ACCESS_LEVEL_MISSING")
        if claim.get("support_verdict") not in {"supported", "limited", "unsupported", "contradicted", "unverified"}:
            problems.append("SUPPORT_REVIEW_MISSING")
        checks.append({"claim_id": cid, "findings": problems})
        findings.extend(problems)
    return result("INCOMPLETE" if findings else "READY_FOR_SEMANTIC_REVIEW", sorted(set(findings)),
                  claims=checks, limitation="Quotation presence does not establish entailment. Assess original evidence independently; human review pending.")


def blast(data):
    qlen = integer(data.get("query_length"), "query_length")
    hit = data.get("hit", {})
    aln = integer(hit.get("alignment_length"), "alignment_length")
    identity = hit.get("percent_identity")
    coverage = hit.get("query_coverage_percent")
    if not isinstance(identity, (int, float)) or not math.isfinite(identity) or not 0 <= identity <= 100:
        raise ValueError("percent_identity must be finite and between 0 and 100")
    if not isinstance(coverage, (int, float)) or not math.isfinite(coverage) or not 0 <= coverage <= 100:
        raise ValueError("query_coverage_percent must be supplied in [0,100]; alignment length includes gaps")
    findings = ["TAXONOMY_NOT_ESTABLISHED_BY_SIMILARITY_ALONE"]
    if coverage < data.get("review_coverage_threshold", 80):
        findings.append("LOW_QUERY_COVERAGE")
    if not data.get("database_name") or not data.get("database_release"):
        findings.append("DATABASE_PROVENANCE_MISSING")
    return result("REQUIRES_REVIEW", findings, query_length=qlen, alignment_length=aln,
                  limitation="Threshold is a review flag, not a universal species cutoff; no search executed")


def design(data):
    required = data.get("required_controls", ["no-template", "extraction-blank", "known-positive", "inhibition"])
    controls = data.get("included_controls", [])
    missing = sorted(set(required) - set(controls))
    return result("INSUFFICIENT_CONTROLS" if missing else "READY_FOR_REVIEW",
                  ["MISSING_CONTROLS"] if missing else [], missing_controls=missing,
                  limitation="Structured checklist only; required controls must be tailored to the assay. No specificity claim.")


def statistics(data):
    findings = []
    if data.get("biological_n_per_group") is not None:
        n = integer(data["biological_n_per_group"], "biological_n_per_group")
        if n < 2:
            findings.append("INSUFFICIENT_BIOLOGICAL_REPLICATION")
        if data.get("reported_n_per_group", n) > n:
            findings.append("POSSIBLE_PSEUDOREPLICATION")
    if data.get("conclusion_type") == "equivalence":
        if data.get("equivalence_margin") is None or not data.get("equivalence_test_performed"):
            findings.append("EQUIVALENCE_NOT_ESTABLISHED")
    if data.get("p_value") is not None:
        p = data["p_value"]
        if type(p) not in (int, float) or not math.isfinite(p) or not 0 <= p <= 1:
            raise ValueError("p_value outside [0,1]")
    return result("UNSUPPORTED" if findings else "REQUIRES_REVIEW", findings,
                  limitation="Checks supplied structured design facts; no statistical test or free-text design interpretation performed")


def contradictions(data):
    groups = {}
    for finding in data.get("agent_findings", []):
        cid = require_string(finding.get("claim_id"), "claim_id")
        groups.setdefault(cid, []).append(finding)
    conflicts = {cid: items for cid, items in groups.items()
                 if len({item["conclusion"].strip().casefold() for item in items}) > 1}
    return result("CONTRADICTION_IDENTIFIED" if conflicts else "NO_TEXTUAL_CONFLICT_DETECTED",
                  ["CONFLICT_ON_SAME_CLAIM", "RETURN_TO_PRIMARY_EVIDENCE"] if conflicts else [],
                  conflicts=conflicts, limitation="Different wording is a review flag; no semantic resolution or majority voting")


def alignment(data):
    records = data.get("records", {})
    refid = data.get("reference_id")
    if not records or refid not in records:
        raise ValueError("alignment needs named records and reference_id")
    lengths = {len(v) for v in records.values()}
    if len(lengths) != 1 or lengths == {0}:
        return result("BLOCKED", ["UNEQUAL_OR_EMPTY_ALIGNMENT_LENGTH"])
    if any(set(seq.upper()) - (IUPAC.keys() | {"-"}) for seq in records.values()):
        return result("BLOCKED", ["INVALID_ALIGNMENT_SYMBOL"])
    ref = records[refid].upper()
    if not ref.replace("-", ""):
        return result("BLOCKED", ["EMPTY_UNGAPPED_REFERENCE"])
    pos, mapping, differences = 0, [], []
    for col, rb in enumerate(ref, 1):
        if rb != "-":
            pos += 1
        mapping.append(pos if rb != "-" else None)
        for sid, sequence in records.items():
            sb = sequence[col-1].upper()
            if sid != refid and sb != rb:
                differences.append({"sample_id": sid, "alignment_column": col,
                                    "reference_position": pos if rb != "-" else None,
                                    "reference_base": rb, "sample_base": sb,
                                    "kind": "gap" if "-" in (rb, sb) else "ambiguous" if rb not in "ACGT" or sb not in "ACGT" else "substitution"})
    if data.get("ungapped_reference") and ref.replace("-", "") != dna(data["ungapped_reference"]):
        return result("BLOCKED", ["UNGAPPED_REFERENCE_MISMATCH"])
    return result("VALID", reference_coordinate_map=mapping, differences=differences,
                  coordinates="1-based alignment and ungapped reference; inserted columns have null reference position",
                  limitation="Checks an existing alignment; does not optimize alignment or normalize indels")


def motif_hits(sequence, motif):
    return [i for i in range(len(sequence)-len(motif)+1)
            if all(set(IUPAC[a]) & set(IUPAC[b]) for a,b in zip(sequence[i:i+len(motif)], motif))]


def pcr(data):
    template = dna(data["sequence"])
    fwd, rev = dna(data["forward_primer"]), dna(data["reverse_primer"])
    if data.get("circular"):
        raise ValueError("circular templates unsupported")
    maximum = integer(data.get("max_product_length", 10000), "max_product_length")
    minimum = integer(data.get("min_product_length", 1), "min_product_length")
    if minimum > maximum:
        raise ValueError("minimum product exceeds maximum")
    if len(template) > 1_000_000 or max(len(fwd),len(rev)) > 200:
        raise ValueError("local educational scan bound exceeded; use a reviewed external engine")
    products = []
    for orientation, seq in (("+",template),("-",revcomp(template))):
        left, right = motif_hits(seq, fwd), motif_hits(seq, revcomp(rev))
        if len(left) * len(right) > 1_000_000:
            raise ValueError("too many candidate pairs; refine primers or use an external engine")
        for a in left:
            for b in right:
                end = b+len(rev)
                if b < a+len(fwd) or not minimum <= end-a <= maximum:
                    continue
                start_coord, end_coord = (a+1,end) if orientation == "+" else (len(seq)-end+1,len(seq)-a)
                product = seq[a:end]
                products.append({"start":start_coord,"end":end_coord,"strand":orientation,
                                 "length":len(product),"sequence":product,
                                 "ambiguous":any(base not in "ACGT" for base in product+fwd+rev)})
    return result("PREDICTED_PRODUCTS" if products else "NO_COMPATIBLE_PRODUCT", products=products,
                  limitation="Linear local templates; zero incompatible bases, IUPAC-compatible possible matches, inward non-overlapping primers, both orientations. No mismatches, thermodynamics, genome-wide specificity or experimental validation.")


def restriction(data):
    sequence, motif = dna(data["sequence"]), dna(data["recognition_site"])
    if data.get("circular"):
        raise ValueError("circular restriction scanning unsupported")
    hits = {}
    for orientation, pattern in (("+",motif),("-",revcomp(motif))):
        for start in motif_hits(sequence,pattern):
            hits.setdefault(start,[]).append(orientation)
    return result("PREDICTED_SITES", sites=[{"start":p+1,"end":p+len(motif),"orientations":v} for p,v in sorted(hits.items())],
                  limitation="User-supplied recognition motif only; possible IUPAC matches. No enzyme database, cleavage offsets, methylation or digest fragments inferred.")


def summary(data):
    values = data.get("values")
    if not isinstance(values,list) or not values or any(type(x) not in (int,float) or not math.isfinite(x) for x in values):
        raise ValueError("values must be a nonempty list of finite numbers; missing data must be handled explicitly")
    return result("DESCRIPTIVE_ONLY", n=len(values), mean=stats.mean(values), median=stats.median(values),
                  sample_sd=stats.stdev(values) if len(values)>1 else None,
                  minimum=min(values), maximum=max(values),
                  limitation="Descriptive numbers; no independence, model assumptions, confidence interval or hypothesis test asserted")


from pcr_bench import prepare as pcr_bench


OPERATIONS = {"pcr-bench":pcr_bench,"fasta":fasta,"frame":frame,"variant":variant,"reference":reference,"sample-ids":sample_ids,
              "doi":doi,"evidence":evidence,"blast":blast,"design":design,"statistics":statistics,
              "contradictions":contradictions,"alignment":alignment,"pcr":pcr,"restriction":restriction,"summary":summary}


def analyze(operation, data):
    if not isinstance(data, dict):
        raise ValueError("analysis input must be a JSON object")
    before = canonical(data)
    payload = OPERATIONS[operation](data)
    assert canonical(data) == before, "analysis modified its input"
    return {"framework_version":VERSION,"operation":operation,"input_sha256":digest(before),
            "parameters":data,"result":payload,"result_sha256":digest(canonical(payload)),
            "human_review":"pending"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command",required=True)
    command = sub.add_parser("analyze",help="offline JSON analysis; output never overwrites a file")
    command.add_argument("operation",choices=sorted(OPERATIONS))
    command.add_argument("input",type=Path)
    command.add_argument("--output",type=Path)
    command.add_argument("--html",type=Path,help="also create an offline report and same-stem JSON companion at fresh paths")
    command.add_argument("--synthetic",action="store_true",help="label HTML as synthetic demonstration data")
    args = parser.parse_args()
    try:
        raw = args.input.read_bytes()
        envelope = analyze(args.operation,load_json(raw))
        envelope["raw_input_sha256"] = digest(raw)
        if args.html:
            from report import build_report
            if args.html.exists() or args.html.with_suffix('.json').exists():
                raise ValueError("report or companion already exists; use fresh paths")
            if args.output and args.output.resolve() in {args.html.resolve(),args.html.with_suffix('.json').resolve()}:
                raise ValueError("analysis output and report/companion must use distinct paths")
            if args.html.suffix.lower() != '.html':
                raise ValueError("report output must end in .html")
            build_report([envelope],synthetic=args.synthetic)
        text = json.dumps(envelope,indent=2,ensure_ascii=False,allow_nan=False)+"\n"
        if args.output:
            with args.output.open("x",encoding="utf-8",newline="\n") as handle:
                handle.write(text)
        else:
            print(text,end="")
        if args.html:
            from report import write_report
            write_report([envelope],args.html,synthetic=args.synthetic,
                         sources=[{"file":args.input.name,"sha256":digest(raw)}])
        return 0
    except (ValueError,KeyError,TypeError,OSError) as exc:
        print(json.dumps({"status":"ERROR","error":str(exc)}),file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
