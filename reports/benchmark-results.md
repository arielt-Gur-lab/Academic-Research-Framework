# Scientific acceptance benchmark results

Executed: 2026-12-02T19:01:57.319363+00:00; ARF 0.2.0; Python 3.12.14.

Counts: PASS: 14; FAIL: 0; PARTIAL: 0; NOT TESTED: 6.

These are actual offline executions against independently authored synthetic fixtures. They do not establish performance on live research data or native agent execution.

| Case | Mode | Grade | Scientific disposition or reason |
|---|---|---|---|
| doi-not-found | deterministic | PASS | UNVERIFIED |
| doi-metadata-mismatch | deterministic | PASS | MISMATCH |
| doi-service-failure | deterministic | PASS | UNVERIFIED |
| citation-unsupported-extrapolation | behavioral | NOT TESTED | Requires a separately executed and scored scientific reviewer; structured guards do not establish semantic reasoning. |
| variant-synonymous | deterministic | PASS | VALID |
| variant-missense | deterministic | PASS | VALID |
| variant-reference-disagreement | deterministic | PASS | BLOCKED |
| frame-incomplete-codon | deterministic | PASS | BLOCKED |
| frame-wrong-offset | deterministic | PASS | BLOCKED |
| reference-missing-accession | deterministic | PASS | BLOCKED |
| reference-version-mismatch | deterministic | PASS | BLOCKED |
| sample-leading-zeros | deterministic | PASS | VALID |
| fasta-ambiguous-dna | deterministic | PASS | VALID_WITH_AMBIGUITY |
| fasta-invalid-symbol | deterministic | PASS | INVALID |
| blast-short-perfect-hit | behavioral | NOT TESTED | Requires a separately executed and scored scientific reviewer; structured guards do not establish semantic reasoning. |
| design-missing-pcr-controls | behavioral | NOT TESTED | Requires a separately executed and scored scientific reviewer; structured guards do not establish semantic reasoning. |
| statistics-pseudoreplication | behavioral | NOT TESTED | Requires a separately executed and scored scientific reviewer; structured guards do not establish semantic reasoning. |
| statistics-nonsignificance-not-equivalence | behavioral | NOT TESTED | Requires a separately executed and scored scientific reviewer; structured guards do not establish semantic reasoning. |
| reproducible-sequence-result | deterministic | PASS | REPRODUCIBLE |
| contradictory-agent-findings | behavioral | NOT TESTED | Requires a separately executed and scored scientific reviewer; structured guards do not establish semantic reasoning. |

The JSON report retains input/result hashes, actual outputs, assertions, timing, tool hash, runtime and Git state. Prior execution snapshots are retained in `reports/benchmark-runs/`.

Behavioral cases remain NOT TESTED in this deterministic runner even if another report later records an agent evaluation; consult that separate report for its actual evidence.

No live API verification, wet-lab assay validation or with/without-skill comparison was performed.
