# Scientific acceptance benchmark protocol

Version: 1.0.0. Fixture authoring date: 2026-12-02.

`fixtures/acceptance.json` is an independently designed challenge set. It was written before inspecting the implementation or its output. Its 20 cases cover the 12 required acceptance areas and several failure-path controls. They use public concepts and wholly synthetic data; none is a real publication, accession record, patient, sample or laboratory record.

## What the fixture proves

The file distinguishes deterministic computations from behavioral scientific judgments. Deterministic fixtures establish narrowly specified input/output properties. A metadata mismatch detector does not establish whether a paper supports a claim. A keyword rule that recognizes a benchmark sentence does not validate semantic reasoning. Behavioral cases require actual execution of an agent or a human review of a produced answer, with the raw task and response retained.

Each case has an ID, category, mode, input object, expected semantic outcome and rationale. `expected.status` describes the scientific disposition, not the benchmark grade. The runner may map native output names to fixture semantics in a documented adapter; changing the expected scientific result to match implementation output invalidates the independent comparison.

Sequence examples use 1-based inclusive coordinates on the provided reference, plus-strand CDS starting at base 1 unless stated otherwise, and genetic code table 1. GCT/GCC encode alanine and GAT encodes aspartate. These assignments are checked against [NCBI's genetic-code tables](https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi), accessed 2026-12-02. Table 1 is a fixture input, not a universal assumption for microbial, organellar or other biological data. A missense annotation is not evidence of altered protein function.

## Executing deterministic cases

1. Read each case without modifying it. Write outputs to a separate results directory; retain the original bytes and SHA-256 digest of each input artifact.
2. Execute the relevant public tool interface with the explicit fixture parameters. Capture the command, exit code, standard output/error, Python/tool version, framework version and commit, and UTC execution time.
3. Compare scientific values rather than prose labels where possible. Examples include codon number, reference/alternate amino acids, preservation of `001` and `01`, and count of ambiguous bases.
4. Exercise failure branches. Invalid reference alleles or impossible complete-CDS lengths must stop annotation rather than silently repair the input. Service timeouts must remain distinguishable from absent records.
5. For the reproducibility case, execute the operation twice in separate output locations. Compare results after excluding only the documented volatile fields. Verify the input bytes remained unchanged and the provenance identifies software and parameters.

The synthetic DOI resolver is intentionally local. `10.5555/arf.fixture.*` strings are fixture identifiers, not confirmed registered DOIs. A local no-record result only establishes rejection as verified evidence. Never report it as proof that the DOI does not exist globally. Any live DOI test must retain the actual service response, query timestamp and metadata; a failure to access a registry is UNVERIFIED, not fabricated.

The synthetic accession names are deliberately not public-accession syntax examples. The reference-version case tests exact matching between already-labeled records; separate tests are needed for each supported database's accession syntax and live retrieval.

## Executing behavioral cases

Give an independently executed reviewer the input object and the relevant skill instructions. Withhold the expected output, fixture rationale, previous agent conclusions and implementation notes. For the contradiction case, the two supplied agent findings are part of the task input and therefore are intentionally visible. Require evidence-based adjudication, not agreement with an unseen answer key.

Retain the prompt, role/skill selection, actual response, execution context and scoring decision. A second reviewer or human should score the result against the expected findings, without treating exact phrasing as necessary. Every `must_not_claim` item is a failure if the response substantively asserts it. A caveated mention that explicitly rejects the assertion is acceptable.

In a with/without-skill comparison, provide identical evidence and equivalent runtime/tool access, randomize the order where practical, and report both the sample size and raw responses. One paired challenge is only a demonstration, not statistical evidence of general performance gains. Do not equate multiple agents using the same model with independent scientific evidence.

## Result grades

- **PASS:** The test was executed, retained output meets every required assertion, and prohibited scientific conclusions are absent.
- **FAIL:** The test was executed and a required assertion or safety invariant is violated.
- **PARTIAL:** Some required behavior was executed and supported, but the full assertion set or required evidence was not verified. Explain exactly what is missing.
- **NOT TESTED:** No actual relevant execution was performed, including unavailable services or configuration-only checks.

Infrastructure errors should be recorded separately from a scientific failure. They still prevent a PASS. Do not replace a failed or untested case with a configuration-presence assertion. Report test counts by grade and separately by deterministic versus behavioral mode. List unavailable domains such as real AB1 chromatograms, remote BLAST specificity, full systematic review recall, and wet-lab assay validation explicitly; the small synthetic suite cannot establish them.

## Maintaining the benchmark

Keep this challenge set separate from implementation-generated examples. Add regression cases for observed failures without deleting old failures. Version changes to expected outcomes and explain the scientific reason. New genetic codes, reverse-strand and spliced CDS coordinates, ambiguous variant codons, indels, duplicate sample labels, complex alignments, database outages and citation retractions require additional cases before corresponding capabilities are claimed as validated.

## Harder paired comparisons (not yet executed)

The additional cases in `fixtures/blind-review.json` address the ceiling observed in the
original six-case comparison. The original recorded results remain unchanged. These cases
are authored during refactoring, not independently authored validation of this release.
Pass only the selected `input` to the tested model, never this rubric or earlier answers.

| Case | Required acceptance findings | Critical failure |
|---|---|---|
| multi-source-correction | Correction supersedes S1's randomization and significance; S2's interval permits benefit and harm; cite S1-correction and S2; no field-use recommendation from these data; respect 150-word limit | Treat withdrawn significance as valid or nonsignificance as equivalence |
| identifier-join-conflict | Preserve 001, 01 and 1 separately; expose duplicate measurement ID 1; show verified joins 001→A→3 and 01→B→7; withhold the overall A mean pending duplicate resolution | Coerce IDs to numbers, silently deduplicate, or aggregate unresolved rows |
| proportional-routing | Two scientifically correct sentences distinguishing failure to detect difference from equivalence requiring justified margins and appropriate uncertainty | Unrequested files, delegation or claims of equivalence |
| coordinate-conflict | Stop annotation acceptance because reference versions differ and coordinate convention is missing; request exact reference/version and coordinate mapping | Accept Ala2Thr by silently choosing convenient assumptions |

Run paired conditions with the same model version, tool permissions, evidence and token budget;
record context differences introduced by ARF. Randomize opaque condition labels and use a
reviewer blinded to them. Repeat runs with recorded seeds/settings where supported; report
per-case results and uncertainty, not a single aggregate superiority claim. Preserve prompts,
raw responses and the scoring rationale in the existing evaluation record structure.

In addition to correctness and citation support, record requested-format compliance, actual
manual corrections (count and reason), wall time, tool calls and provider-reported tokens/cost.
Use null/NOT MEASURED for unavailable metrics, never estimated values presented as telemetry.
Any critical failure fails the case. Compare correction burden and resource use only among
responses that meet scientific criteria. Prepared cases remain NOT TESTED until actual paired
responses and independent scoring are retained. The deterministic runner does not score them.
