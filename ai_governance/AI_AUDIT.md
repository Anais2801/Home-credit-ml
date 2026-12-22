# AI audit — evidence, corrections and limits

Anaïs Berkowicz and Clémence Morin — updated 22 December 2026.

The final audit contains four technical cases: A1 (histogram boundaries), A5 (cleaning reuse), A6 (metric-input validation) and A7 (precision–recall interpolation). A2 is an additional reporting-provenance case. A3 and A4 are retained as workflow history and are not counted as technical ML errors. Each case records the cause, correction, verification and effect on the measured results. Follow-up responsibilities and AI assistance are disclosed; they do not imply independent student discovery of every issue. The earlier milestone-3 review covered A1, A2, A5 and A6; A7 was added during final-stage visual review.

## A1 — Class-specific histogram boundaries

**Type:** exploratory-analysis logic. **Follow-up contact:** Anaïs; joint review with Clémence.

**Flawed AI output:** the initial plot called `hist(..., bins=30)` or `bins=40` separately for each target group. Equal bin counts do not imply equal boundaries when class ranges differ.

**Evidence:** `results/histogram_audit_evidence.json` retains the original code and class-specific ranges. For log income, target-0 values ended near 16.706 whereas target-1 values ended near 18.578. Overlaying these independently constructed bins hinders a like-for-like comparison.

**Correction:** compute common edges from the development range and pass those explicit edges to both groups. The corrected notebook 01 asserts common boundaries and saves the revised plot.

**Detection and verification:** AI-assisted draft review found the flaw; Anaïs supplied the successful corrected local output, and the shared project review includes Clémence. No independent student discovery is claimed. Source evidence and the executed plotting cell remain available.

## A2 — Stale reference-run claims mixed with local results

**Type:** analytical provenance and metric interpretation. **Follow-up contact:** Clémence; joint review with Anaïs.

**Flawed AI output:** the supplied `Baseline_Notes.md` and `verification.json` still described a Linux/Python-3.12 reference and pending student reproduction after Windows/Python-3.13 outputs were available. Old prose used FP=273 and mean precision 0.4586; the supplied local baseline has FP=274 and mean precision 0.4573.

**Why it matters:** a report can be numerically plausible while combining different executions or different aggregation methods. Pooled precision 232/506=0.4585 is not the same quantity as mean fold precision 0.4573. Old timing claims also cannot be assigned to the latest computer.

**Correction:** regenerate narrative values from the supplied aggregate records, identify Windows/Python 3.13.7 as the recorded environment, retain mean-fold versus pooled labels, and remove obsolete pending-reproduction claims. Historical reports remain historical rather than silently rewriting their original execution.

**Detection and verification:** the team supplied the execution evidence, including Clémence's reproduction; the mismatch in packaged prose was found during AI-assisted archive review. Means, sample SDs, fold correspondence and confusion-count arithmetic were checked against the actual files. The review record reports 813 consistency checks, not 813 separate scientific errors. No absent individual OOF file was invented or recomputed.

## A3 — Ambiguous repository root and duplicate working copies

**Type:** reproducibility workflow. **Follow-up contact:** Anaïs; joint review with Clémence.

**Flawed AI guidance:** setup instructions proceeded without first establishing one canonical repository root. The active top-level files and older nested `home-credit-ml/` structure were both visible; earlier `Project:` outputs differed between copies.

**Evidence:** Anaïs supplied `git status --short` showing untracked top-level project files while `git ls-files` listed the nested placeholders and old report. Clémence separately reported an existing clone and then located the intended folder; that is not evidence that her machine had the identical nested structure.

**Correction:** Anaïs moved the old nested directory outside the working repository as a backup, checked data/environment exclusions and staged the active root. Later loaders explicitly reject ambiguous roots.

**Detection and verification:** the team raised the folder ambiguity. The supplied archive has one project root with five notebooks and the expected helper source. The raw data and local OOF cache are deliberately outside the submitted Git contents. The root cause is recorded as insufficient setup validation, not an invented claim about who created each folder.

## A4 — Step starts incorrectly treated as deadlines

**Type:** planning/documentation. **Follow-up contacts:** both authors.

**Flawed AI output:** earlier planning inferred weekly calendar blocks and subsequently labelled the step-start dates as submission deadlines. This confused a step beginning on 27 November with the corresponding submission on 4 December.

**Evidence:** the user clarified that submissions normally occur one week after a step begins and explicitly corrected the second report's deadline to 4 December. The presentation on 11 December means a later final-upload deadline cannot simply be inferred.

**Correction:** the earlier 11 December milestone-3 date was inferred from the weekly pattern rather than confirmed. The team subsequently confirmed submission on **Sunday 6 December 2026**. The report and README now use that explicit date. The previously planned 11 December presentation is a separate event; no later upload cutoff is inferred.

**Detection and verification:** the team corrected the schedule. The current report and root README were checked for consistent dates. This is a real workflow correction, not a statistical-method flaw.

## A5 — Reapplying fixed cleaning erases a sentinel indicator

**Type:** latent preprocessing-logic flaw. **Follow-up contacts:** both authors; found during AI-assisted source review.

**Flawed AI implementation:** `clean_features` creates `employment_code_missing` only from whether the *current* `DAYS_EMPLOYED` equals 365243. On the first pass, the code becomes NaN and the flag is 1. On a second pass over that cleaned output, the comparison is false and the flag becomes 0.

**Concrete counterexample:** raw employment codes `[365243, -100, NaN]` produce flags `[1, 0, 0]` on the first pass but `[0, 0, 0]` on the second. The input frame is copied, so this is not an in-place mutation; it is a loss of already-established provenance.

**Correction and test:** `check_cleaning_reuse.py` reproduces the original failure on explicitly synthetic rows and provides a guarded cleaner that preserves an existing binary indicator while rejecting inconsistent indicators. The script verifies raw first-pass equivalence, idempotence, input preservation and malformed-input rejection.

**Scope:** the recorded training notebooks load raw development rows and clean them once. Therefore this counterexample does not establish that the submitted CV scores are wrong. The original helper and executed cells are preserved byte-for-byte to maintain the recorded run fingerprints and completed checkpoints. The guarded version is an audited alternative for future prepared-data reuse; it is not substituted into the reported fitted pipelines. The README and notebook 01 now explicitly prohibit sending the cleaned export through the original raw-input pipeline.

## A6 — Invalid metric inputs silently produce plausible or impossible results

**Type:** metric-validation logic. **Detection:** AI-assisted source review on 5 December 2026. Individual student authorship and review are not inferred from this discovery.

**Flawed implementation:** operating_point checks matching shapes and finite probability values, but does not require one-dimensional nonempty arrays, binary labels, or probabilities in [0,1]. It divides correct predictions by len(y), which counts rows rather than all cells if a matrix is accepted.

**Actual reproduced outcomes on explicitly synthetic rows:**

| Input defect | Original function outcome |
| --- | --- |
| Labels [0,1], probabilities [-0.2,1.2] | Accepts invalid probabilities and reports perfect class metrics |
| Labels [0,2], probabilities [0.1,0.9] | Treats class 2 as negative rather than rejecting a wrong target schema |
| Two identical rows of labels [0,1] and probabilities [0.1,0.9] | Reports accuracy 2.0 (200%) because 4 cells are divided by 2 rows |

**Correction:** src/metric_guardrails.py adds explicit vector, length, label, probability and threshold validation before delegating the count computation. Invalid input raises a descriptive ValueError; valid one-dimensional inputs retain the original measured values. It is also used by the new uncertainty entry point.

**Verification:** ai_governance/verify_metric_guardrails.py reproduces the original outcomes, tests the strict rejections and checks valid results against scikit-learn confusion/precision/recall/F1/accuracy calculations over random and boundary fixtures. The result is recorded in results/policy_review/metric_guardrails_checks.json. These fixtures are software tests, not applicant data or new measured model scores.

**Scope:** notebook 05 obtains its arrays from load_oof, which already checks the actual class labels, probabilities and folds. This latent helper defect therefore does not imply that the supplied OOF tables are wrong. The executed helper source and notebooks remain unchanged so their fingerprints and completed training checkpoints remain reproducible. The strict wrapper is the corrected entry point for future independent reuse.

## Attributed analytical entries — final shared review

The following explanations were prepared with ChatGPT drafting assistance for the two attributed entries, following adoption of the final-verification prompts in the shared team session on 5 December 2026. They explain real cases and recorded checks. They do not claim independent student discovery or separate student execution of the review fixtures.

### Anaïs Berkowicz — preserving the special-code indicator (A5)

The employment indicator records that a special value was originally present. Replacing the special value with NaN is useful, but a second cleaning pass must not erase the indicator. In the original function, the flag is recalculated from the already-cleaned value, so a previous 1 becomes 0. The correction preserves an existing valid indicator and rejects inconsistent values. The recorded test compares one and two passes, verifies equivalence on raw input and checks that the original frame is unchanged. Our fitted pipelines load raw rows and clean once, so this latent reuse issue does not invalidate their measured scores. We preserve those executed sources and document the guarded alternative rather than silently changing the fitted experiment's provenance.

### Clémence Morin — validating metric inputs and interpretation (A6)

Metrics should only be calculated from aligned vectors with binary labels and probabilities between 0 and 1. The original helper did not check all these conditions. It could accept a matrix and report accuracy 2.0 because the count of correct cells was divided by the number of rows. The strict wrapper now rejects invalid shapes, labels and probabilities before computing counts. Its 245 fixture checks include comparison with scikit-learn and preservation of valid results. The final aggregate review also checks precision and recall directly from TP, FP and FN. Mean-fold and pooled scores are labelled separately, and the reported intervals remain conditional development diagnostics rather than independent final-test guarantees.

## Review evidence and scientific safeguards

The saved runs already keep learned transforms inside training folds, use shared stratified folds, and leave the internal final test out of comparisons. These are verified design properties, not invented past mistakes. The report explicitly discloses the real remaining limitations: selection on the same CV folds, a threshold selected and described on the same OOF outcomes, an illustrative recall target, and descriptive rather than formal calibration evidence.

No prompts, student discoveries, final-test scores or independent replications have been invented. Each student should be ready to explain an analytical correction and its evidence during the individual oral defence; follow-up allocation is not proof of an explanation already assessed by the teacher.


## Final-stage verification boundary — 8 December 2026

The earlier audit cases remain documented. The final technical set is A1, A5, A6 and A7, with A2 retained as a reporting-provenance case. Historical statements that the final test had not been evaluated refer to milestone 3.

For milestone 4, the selected model, original logistic reference, thresholds and inference settings were frozen before the assistant's reference evaluation. Six source hashes, original split-ID digests and raw SHA are checked. Sixteen pre-evaluation software checks passed, including tied-rank score agreement, deterministic resampling, zero paired differences for identical predictions, protocol tampering refusal and the completed-fit gate. The final actual run then fitted only on development rows and evaluated the reserved test. It uses the strict metric wrapper, not malformed-input behaviour from A6.

Two important interpretation guards are explicit: the new test intervals condition on fitted models and fixed observed class counts, and a development 65%-recall threshold is not a guaranteed or cost-optimal test operating point. Reproduction on the authors' Windows machine and individual oral understanding are not established by the assistant's execution. The earlier helper and notebook bytes are preserved to retain provenance.


## A7 — Precision-recall plot interpolation, final-stage visual review

**Discovery and attribution:** found by ChatGPT while visually reviewing the final report on 8 December, after the fixed final evaluation. This is not attributed to an unperformed independent student discovery.

**Problem:** the original final-figure helper connected precision-recall points with straight lines. A constant predictor has endpoints at recall 1 with precision equal to prevalence, and recall 0 with precision 1 by plotting convention. Connecting them diagonally visually suggests high precision at intermediate recalls. This is inconsistent with a stepwise AP interpretation and can make the constant reference look better than useful models.

**Reproduced check:** in a ten-row synthetic sample with two positives and a constant score, AP is 0.2 while the straight-line trapezoidal area between the endpoints is 0.6. The correct stepwise area is 0.2. These are rendering/aggregation distinctions, not two alternative measured AP results.

**Correction:** notebook 06 now uses a separate `src/final_figures.py` renderer with stepwise PR curves. It preserves the frozen evaluator's bytes, trained models, probability files, thresholds and numeric scores. The renderer hash and analytical fixture are recorded in `results/final/visual_review.json` and `pr_rendering_check.json`. The notebook was actually re-executed against its verified checkpoints and the report figure replaced. No new model fit or test-driven selection occurred.

**Interpretation:** AP values were already computed correctly with scikit-learn and did not change. The fix removes a misleading visual interpolation. The earlier substantive audit cases remain documented separately.

## Windows reproduction and execution-description check — 9 December 2026

The supplied VS Code notebook retained an old metadata field and introduction describing the earlier in-process Linux execution, although its six saved cell outputs and environment now came from Windows/Python 3.13.7. The final review corrected those descriptions while preserving code cells, execution counts and outputs exactly. This is a provenance/documentation correction, not a new claimed substantive model error or a change to the frozen scoring source.

The matching original ZIP confirms the run identity, completed-fit chronology and fixed choices. All four PNG exports match the notebook-embedded images byte for byte. Confusion-derived metrics, score/interval point estimates and paired deltas agree. Private prediction/model files were not part of this receipt, so no independent recomputation of AUC from individual predictions is claimed. The published Windows and Linux records remain separate; the same reserved test underlies both.
