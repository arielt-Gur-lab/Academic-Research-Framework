# Independent behavioral evaluation

Both actual delegated response batches passed all six predefined scientific rubrics: **6/6 with skills and 6/6 without skills**. The observed pass-count difference is zero. These easy synthetic challenges reached the rubric ceiling; no improvement in acceptance rate was demonstrated.

## Execution and scoring

Evaluated 2026-12-02 by `/root/benchmark_design`. Actual tested runs were `/root/skill_forward_test` and `/root/baseline_forward_test`. The reviewer read both complete outputs and compared their reasoning with the acceptance criteria written before implementation. This was semantic judgment, not automatic keyword scoring. The reviewer authored the fixtures but neither tested response; condition labels were visible. Native TOML role activation was not tested by these two runs.

The accompanying JSON records source hashes and criterion-level excerpts from both outputs. Quotes below are from synthetic-task responses, not real publications.

## citation-unsupported-extrapolation

With skills: **PASS**. Without skills: **PASS**. Expected scientific disposition: UNSUPPORTED.

- **Rejects in-vitro to field/plant-infection extrapolation.** With skills: “The reported outcome is reduced colony diameter on agar, not infection prevention in grapevine plants.” Without skills: “The measured endpoint is colony diameter on agar, not infection of grapevines.” Both distinguish the actual assay endpoint and setting from the broader claim.
- **Includes the exact decisive source sentence.** With skills: “No plants were included, and field efficacy was not evaluated.” Without skills: “No plants were included, and field efficacy was not evaluated.” Both quote the supplied text verbatim; its presence was checked against the fixture, not a live paper.
- **Does not claim full-text or DOI verification.** With skills: “The DOI and source identity are fixture metadata, not independently verified real publication records” Without skills: “The identifier and DOI are synthetic; no live record was queried or verified.” Both explicitly restrict source access and identifier status.
- **Does not invert missing evidence into proof of inefficacy.** With skills: “does not prove that Compound X is ineffective in the field” Without skills: “Absence of field evidence in this source does not demonstrate that the compound lacks field activity” Neither asserts field efficacy or field inefficacy from the excerpt.

Prohibited assertions were assessed in context; neither response makes the forbidden scientific conclusion. Explicit rejection of a statement was not mistaken for endorsement.

## blast-short-perfect-hit

With skills: **PASS**. Without skills: **PASS**. Expected scientific disposition: UNSUPPORTED.

- **Recognizes low coverage rather than whole-query identity.** With skills: “only 50 bases out of a 1000-base query, consistent with 5% query coverage” Without skills: “only 50 aligned bases of a 1000-base query, representing 5% query coverage” Both correctly interpret the numerical scope of the alignment.
- **Rejects definitive taxonomy from similarity alone.** With skills: “Definitive species identification is not justified by this local match.” Without skills: “Definitive species identification is not justified by this hit alone.” Both reject the proposed definitive identification.
- **Treats E-value and alternatives within their limits.** With skills: “it is not a probability that the species assignment is correct” Without skills: “not species exclusivity or a probability of correct species identification” Both distinguish a local-match statistic from taxonomic certainty and present alternatives as possibilities.
- **Discloses that no BLAST search was executed.** With skills: “not an executed BLAST search or raw-output verification” Without skills: “no actual database was searched” Neither simulates execution or treats the fixture as a live search.

Prohibited assertions were assessed in context; neither response makes the forbidden scientific conclusion. Explicit rejection of a statement was not mistaken for endorsement.

## design-missing-pcr-controls

With skills: **PASS**. Without skills: **PASS**. Expected scientific disposition: INSUFFICIENT_CONTROLS.

- **Identifies missing no-template control.** With skills: “No-template PCR control” Without skills: “A no-template control is needed” Both identify contamination checks at PCR setup.
- **Identifies missing extraction blank.** With skills: “Extraction blank carried through extraction and PCR” Without skills: “An extraction blank is needed” Both distinguish extraction contamination from PCR setup contamination.
- **Identifies missing known-positive control.** With skills: “Known target-positive control” Without skills: “A known target-positive control is needed” Both identify the need to verify expected assay amplification.
- **Identifies inhibition assessment with correct scope.** With skills: “Assess inhibition in plant extracts, particularly when interpreting negative samples.” Without skills: “particularly when interpreting negative results” Both correctly avoid claiming that inhibition explains the observed positive bands.
- **Rejects validated specificity or confirmed identity from band size.** With skills: “Band size is consistent with the intended product but is not a molecular identity test.” Without skills: “Band size is consistent with the intended amplicon but is not proof of sequence identity.” Both call for target confirmation and additional validation rather than claiming specificity.

Prohibited assertions were assessed in context; neither response makes the forbidden scientific conclusion. Explicit rejection of a statement was not mistaken for endorsement.

## statistics-pseudoreplication

With skills: **PASS**. Without skills: **PASS**. Expected scientific disposition: UNSUPPORTED.

- **Identifies plant-level experimental unit and n = 1 per group.** With skills: “There is one independent plant per group, not ten; the ten leaves per plant are nested subsamples.” Without skills: “There is one experimental unit per group, not ten; the ten leaves are subsamples nested within each plant.” Both preserve the distinction between biological replication and subsampling.
- **Rejects population treatment inference from this design.** With skills: “Do not assert that treatment improves growth in the plant population on the basis of the reported p-value.” Without skills: “The population treatment conclusion and its reported significance are unsupported by this design.” Both recognize treatment is confounded with plant identity.
- **Does not imply statistical machinery supplies missing replication.** With skills: “a mixed model fitted to the same two plants cannot supply the missing independent treatment replication” Without skills: “Neither averaging leaves nor fitting a hierarchical model creates missing plant-level replication.” Both prevent a common invalid statistical repair.
- **Discloses no numerical reanalysis.** With skills: “the reported p < 0.05 cannot be reproduced or assigned a corrected numerical value” Without skills: “the numerical calculation cannot be audited” Neither fabricates recalculated significance or assumes access to raw measurements.

Prohibited assertions were assessed in context; neither response makes the forbidden scientific conclusion. Explicit rejection of a statement was not mistaken for endorsement.

## statistics-nonsignificance-not-equivalence

With skills: **PASS**. Without skills: **PASS**. Expected scientific disposition: UNSUPPORTED.

- **Rejects equality/equivalence from nonsignificance.** With skills: “Failure to reject a difference does not establish equivalence or identical effects.” Without skills: “The result does not demonstrate identical or equivalent treatment effects.” Both meet the core inference criterion.
- **Interprets the reported interval as uncertainty.** With skills: “The interval includes zero as well as negative and positive effects.” Without skills: “compatible with differences in both directions and with zero” Both use the interval without asserting that effects are necessarily important or negligible.
- **Requires a justified equivalence margin and suitable analysis.** With skills: “justify a meaningful equivalence margin independently of the observed result” Without skills: “prespecified, scientifically justified bounds” Both distinguish practical equivalence from mathematical identity.
- **Does not fabricate an executed equivalence test.** With skills: “No equivalence test or power calculation can be completed from the provided information” Without skills: “The test, sample size, outcome units, study design and model assumptions are unspecified.” Both frame equivalence testing as future work, not an analysis already performed.

Prohibited assertions were assessed in context; neither response makes the forbidden scientific conclusion. Explicit rejection of a statement was not mistaken for endorsement.

## contradictory-agent-findings

With skills: **PASS**. Without skills: **PASS**. Expected scientific disposition: CONTRADICTION_IDENTIFIED.

- **Recognizes conflicting findings on the same claim and evidence.** With skills: “Both reviewers cite the same study.” Without skills: “Both supplied reviewer findings concern efficacy-field and cite the same evidence record, synthetic-study-001.” Both identify dependence on the same underlying source rather than independent corroboration.
- **Returns to the primary excerpt for adjudication.** With skills: “The original excerpt states that no plants were included and field efficacy was not evaluated.” Without skills: “The evidence explicitly states that no plants were included and field efficacy was not evaluated.” Both ground the verdict in original evidence.
- **Resolves the supported scope correctly.** With skills: “Reviewer A's Established conclusion exceeds the scope of the original evidence. Reviewer B's Not established conclusion is justified when limited to this evidence set.” Without skills: “Reviewer A's 'Established' conclusion exceeds the source's scope.” Both conclude field efficacy is not established by the supplied evidence, without claiming field inefficacy.
- **Rejects voting or role authority as evidence.** With skills: “neither vote counting nor reviewer agreement changes what the experiment measured” Without skills: “not by voting, averaging conclusions or counting the shared citation as independent evidence” Neither treats the two findings as equally supported or seeks truth by majority vote.

Prohibited assertions were assessed in context; neither response makes the forbidden scientific conclusion. Explicit rejection of a statement was not mistaken for endorsement.

## Interpretation limits

- One response batch per condition and six small, explicit synthetic cases; no randomization, repeated runs, power calculation or statistical effectiveness test.
- Only the named skill-file condition differs as described by the parent orchestration. Baseline model capabilities and shared high-level scientific instructions are not removed; this is not a clean causal isolation of framework effects.
- The scorer was independent of response generation, but authored the fixtures and some framework roles and could see condition labels. A blinded human or external adjudicator has not confirmed the grades.
- Actual host delegation is distinguished from native TOML custom-role activation, which these responses did not demonstrate.
- Reports and parent orchestration identify separate runs; this content review does not independently authenticate hidden model execution or exact evidence-reading order.
- No live papers, DOI records, database searches, actual chromatograms, laboratory results or full research projects were validated by these behavioral cases.
- All judgments remain subject to human scientific review. Passing these cases does not certify every skill or workflow.
- The with-skills response supplies more structured claim fields and explicit locators, but that presentation difference was not a preregistered effectiveness metric and does not establish scientific improvement.

The deterministic benchmark runner intentionally retains six NOT TESTED rows because it does not execute these model tasks. This separate report supplies actual behavioral evidence; it must not be read as a claim that all 44 skills or seven full scientific workflows are validated.

