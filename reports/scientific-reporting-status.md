# Scientific reporting implementation — 2026-12-02

## Stage 1 — output audit: complete

Audited the Expected outputs of all 44 original canonical skills and 12 portable agents.
Original text and source hashes are retained in output-format-audit.json and .md.
Format choices: 28 HTML-preferred for substantial results, five conditional, nine native-first,
and two dependent on external trace/tree presentation. No dashboard changes were made by this work.

## Stage 2 — shared renderer: complete for the bounded first release

tools/report.py consumes actual ARF analysis envelopes or explicitly supplied evidence sections.
It produces self-contained offline HTML and a JSON companion, validates result/parameter hashes,
escapes untrusted content, rejects malformed coordinate maps and refuses existing output paths.
It does not recompute scientific analyses or authenticate the truth of supplied judgments.

Implemented searchable/sortable tables, evidence/quotation matrices and DOI links, colored
alignments with coordinate maps, SNV/codon views, predicted PCR and recognition-site maps,
descriptive observation plots, methods/provenance, visible missing evidence and RTL layout.
Words and scientific identifiers are indivisible; cells expand and wide tables scroll on screen.
Wide tables scale together in print. Extremely wide tables may require larger paper for readability.

## Stage 3 — integration and verification: complete for the first release

Added interactive-scientific-reporting (45 skills total), updated all original skills and 12 agent
instructions, and assigned the reporting skill to ten relevant roles. All seven workflows have
additive reporting contracts; their original requires/produces handoffs remain intact. Regenerated
native roles, registries, portable ChatGPT exports and the plugin package including renderer assets.
The CLI supports --html alongside scientific analysis and a separate multi-result report command.

Verified run: scientific-reporting-final/. Eight real CLI analyses on explicitly synthetic inputs
produced four HTML reports: sequence findings, literature evidence, integrated research and RTL.
Raw fixture inputs, result envelopes, JSON companions, commands and hashes are retained in the run.
Earlier example/verified directories preserve the earlier iterations; final/ is the current output.

Validation evidence:

- unittest discovery: 103 tests ran successfully, one skipped because unprivileged Windows symlink
  creation is unavailable. This total includes the repository's concurrent dashboard tests.
- Existing acceptance benchmarks: 14 PASS, zero FAIL, six NOT TESTED. Behavioral scenarios without
  executed scientific evidence retain NOT TESTED; the renderer does not turn these into passes.
- tools/validate.py: PASS, 45 skills, 12 agents, seven workflows; generated-source consistency checked.
- Actual Chromium 151.0.7922.34, offline: all four reports passed embedded/downloaded JSON equality,
  filtering/reset, sort-state changes, no page errors, zero HTTP requests, mobile overflow checks,
  unbroken words on mobile and print, and print restoration of filtered rows and collapsed methods.
- Browser screenshots and print PDFs are in scientific-reporting-final/provenance/browser/.
  Screenshots of variant, alignment, evidence, mobile, RTL and print views were visually inspected.
- Independent host subagent /root/reporting_audit reviewed original code and reproduced two issues:
  coordinate-map HTML injection and null-source rendering failure. Both were corrected with tests.
  The same subagent performed the separable initial audit/instruction integration; its review was
  independent of renderer authorship, not a claim of independent scientific analysis.
- The skill-creator quick validator could not run because PyYAML is absent. ARF's own frontmatter,
  required-heading and export validation passed. No dependency was installed for that optional check.

## Stage 4 — specialized external viewers: remaining

Interactive AB1 chromatograms, phylogenetic tree viewers, external statistical figure embedding,
specialized experimental-design diagrams and PCR decision-tree interactions are not implemented.
Their supplied findings can be presented as evidence tables with honest limitations. Real trace
decoding, phylogenetic inference, genome-wide specificity and inferential statistics still require
their own engines and validation. No real biological dataset or authenticated ChatGPT import was
validated in this implementation. RTL layout is supported; the interface labels remain English.

## Usage monitoring

Observed weekly account usage: 23% → 28% → 33% → 37% → 42%. The observed increase is 19 percentage
points, with 58% remaining at the final sample. This is account-wide usage, not an attribution of
19% exclusively to this chat: concurrent chats and measurement rounding can contribute. Reset
timestamp stayed unchanged. See scientific-reporting-usage.json for the measurement checkpoints.
