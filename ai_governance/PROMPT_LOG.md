# Critical AI interactions — development and final-stage record

Anaïs Berkowicz and Clémence Morin — updated 22 December 2026.

## Recording convention

Entries P1–P4 retain genuine request excerpts from the shared conversation. They are excerpts rather than complete transcripts; their English explanations are summaries. P5–P6 are the two final-verification formulations proposed with ChatGPT assistance and explicitly adopted in the shared team session. Their validated French wording is retained exactly with an English summary. They are dated as current interactions, not backdated or presented as independently written historical prompts. Earlier output-only quotations have been replaced by actual request evidence. The stage-4 section summarises the team's requests; original message excerpts are retained separately.

The authors met and carried out milestone 3 together. The log records each member's attributed final-review entry alongside their joint work. Drafting assistance and shared-session adoption are explicit; no separate independent discovery or verification by either student is invented.

## P1 — Project scope and course requirements

**Participants:** Anaïs and Clémence; supplied through the shared conversation during the initial project setup.

**Exact excerpt of the original request (French):**
```text
Le but est de faire un bon projet et de respecter les consignes.
```

**Reformulated English summary:** Establish the project scope and an experimental plan consistent with the course requirements and the supplied Home Credit data.

**Assessment of the original request:** the excerpt sets the objective but does not itself specify the data schema, validation boundaries or statistical assumptions. It must not be presented as a fully constrained technical prompt.

**Safeguards implemented subsequently:** identify TARGET and SK_ID_CURR; reserve the internal final test; record source fingerprints and partition IDs; keep learned transformations inside training folds. These safeguards were developed in the assisted workflow rather than quoted as instructions contained in this excerpt.

**Evidence:** notebooks 01–02, split checks and the data-quality records.

## P2 — Preserve the team's measured visual evidence

**Participants:** both authors; request supplied through the shared conversation.

**Exact excerpt of the original request (French):**
```text
pour les graphes mis dans le rendu je prefererais que ca soit des graphes qui viennent de moi plutot
```

**Reformulated English summary:** Use graphs produced by our own notebook execution in the report, so that the visual evidence matches the measured results.

**Constraint and verification:** preserve the exported PNG bytes and distinguish development-only figures from independent final-test evidence. Shared histogram bins and curve aggregation require separate analytical checks; provenance alone does not establish statistical correctness.

**Evidence:** original exports in results/figures and results/step3/figures; unchanged-source checks in results/verification.json.

## P3 — Reproduce the third notebook before publication

**Participant supplying the original request:** Clémence, explicitly identified in the conversation. The project decisions remain shared.

**Exact excerpt of the original request (French):**
```text
je le lancerais et je ferais les tests avec toi, si c'est concluant on l'enverra sur github
```

**Reformulated English summary:** Execute notebook 03 on Clémence's machine, inspect the measured comparisons together and publish only after checking the run.

**Assessment and subsequent safeguards:** the original message requests testing but does not state its exact statistical design. The implemented test uses four configurations and the same five development folds, no final refit, no final-test selection, and a repeated-baseline comparison. These details are recorded as implemented safeguards, not fabricated verbatim student instructions.

**Outcome:** 20 fits completed; repeated C=1 fold AUCs agree exactly. The C=0.1 gain is small and does not establish statistical superiority. Evidence is retained in notebook 03 and its candidate/environment files.

## P4 — Audit compliance against the supplied policy

**Participants:** shared project session, milestone-3 documentation review.

**Exact original request (French):**
```text
ok dot nous a rappelé ca, il faudrait qu'on modifie, d'ailleurs je veux bien que tu verifie en ce qui concerne les autres regles si tout est ok
```

**Reformulated English summary:** Recheck the milestone-3 package against the Project Brief & Governance Policy, correct verifiable issues and distinguish completed checks from the individual evidence still needed.

**Scope of the review:** inspect author-level entries, actual prompt evidence, substantive error cases, code boundaries, uncertainty reporting and archive naming. Preserve the measured models, saved outputs and closed final test. Do not invent individual authorship, prompts or interval results.

**Outcome:** the previous package did not establish individually authored entries; result excerpts were insufficient prompt evidence. A genuine missing validation boundary in operating_point was reproduced and a strict entry point was added. The team has now supplied the completed local 1,000-repetition conditional OOF analysis. Its six-decimal terminal summary is integrated into the report with scope limits. The two AI-assisted final-review entries were subsequently adopted in the shared session and processed as P5–P6. The actual group number remains unavailable for final naming.

### P4 follow-up — milestone 4, summary of team requests

**Original request excerpts (French, shared session on 8 December):**
```text
ok faut qu'on commence a faire la step 4
```
```text
faudra surtout qu'on s'y prenne a l'avance car parfois il y avait des cellules de code qui etaient hyper longue
```
The team specified approximately ten minutes for the common presentation.

#### Anaïs Berkowicz — preparation and final model training

**Module follow-up:** data preparation and advanced model development, consistent with the existing ownership matrix.

**Request summary (French):**
```text
On passe au notebook 6 pour l'évaluation finale. Reprends la régression logistique, CatBoost et le modèle constant déjà prévus. Vérifie que l'apprentissage utilise seulement les données de développement et que les seuils restent ceux choisis à l'étape 3. Prévois une sauvegarde après chaque entraînement, car certaines cellules sont longues, puis explique l'ordre d'exécution.
```

**English summary and recorded checks:** retain the selected pipelines and development-selected thresholds, train only on development rows, and checkpoint each completed fit. The frozen protocol checks the original source and partition identities. The supplied Windows records show that all fits finished before test evaluation, with 246,008 development rows and no test outcomes used for fitting. Logistic and CatBoost training took 181.58 s and 519.67 s. These records document the shared project execution.

#### Clémence Morin — result verification and final reporting

**Module follow-up:** baseline/evaluation and reporting, consistent with the existing ownership matrix.

**Request summary (French):**
```text
À partir du notebook 6 exécuté et des résultats envoyés, vérifie que les tableaux et les graphiques sont cohérents. Explique la précision, le rappel et les intervalles, notamment le compromis entre les cas détectés et les fausses alertes. Utilise ensuite nos graphiques pour actualiser le rapport et préparer une présentation en anglais d'environ dix minutes à deux, sans relancer les entraînements.
```

**English summary and recorded checks:** reconcile the supplied aggregate results, confusion matrices and original figures, explain conditional uncertainty and alert burden, then update the final report and common presentation. All six supplied code cells executed without a recorded error; all four notebook-embedded PNGs match the original exported figures byte for byte. Preserve actual code, execution counts and saved outputs; correct stale execution descriptions only. Private individual prediction/model files were not supplied for a fresh independent score recomputation.

**Shared decision and outcome:** use Windows run `cd613bc7b996042b` as the report basis, retaining the earlier assistant-supported Linux run `8fc1a57f00ccdff3` separately. Both use the same held-out sample, so this is not a second independent validation. Windows logistic AUC is 0.7490595618264853 and CatBoost AUC is 0.7624704460460193. Their paired difference is 0.013410884219534291 with nominal conditional interval [0.010422506343441917, 0.016317323870653263]. Model choices and thresholds were not retuned. The final documents use the team's original PNGs; final publication and individual oral preparation remain separate actions.

## P5 — Anaïs Berkowicz: final cleaning verification

**Entry attribution:** Anaïs Berkowicz; prepared with ChatGPT drafting assistance and adopted in the team's shared session on 5 December 2026. This is a new final-review request, not a reconstruction of an earlier prompt.

**Approved prompt (French, exact validated wording):**
```text
Avant de rendre le projet, vérifie que notre nettoyage traite correctement les valeurs particulières de `DAYS_EMPLOYED` et `CODE_GENDER`. Vérifie aussi qu’appliquer le nettoyage deux fois ne fait pas perdre d’information. S’il y a un problème, explique-le avec un petit exemple et teste la correction. Conserve les données d’origine, les entraînements déjà terminés et le test final à part.
```

**English summary:** Check fixed special-code handling and preservation of the employment indicator under repeated cleaning; demonstrate and test corrections while preserving the original data, completed fits and reserved final test.

**Response and verification:** the reproducible synthetic example [365243, -100, NaN] confirms the original flag changes from [1,0,0] after one pass to [0,0,0] after two. The guarded cleaner retains [1,0,0], matches raw first-pass behaviour and leaves input data unchanged. The test also checks the unknown-gender replacement and rejects inconsistent existing indicators. The audit script was rerun during the final AI-assisted review; no separate student test execution is inferred from this review.

**Decision and evidence:** retain the raw-input/one-cleaning-pass training path and preserve the executed helper source/checkpoints. The guarded alternative is documented for future reuse of prepared data. See audit A5, check_cleaning_reuse.py and results/policy_review/approved_prompt_review.json. Data-dependent imputation remains within training folds.

## P6 — Clémence Morin: final metric and uncertainty verification

**Entry attribution:** Clémence Morin; prepared with ChatGPT drafting assistance and adopted in the team's shared session on 5 December 2026. This is a new final-review request; the original discovery and execution evidence remain separately identified.

**Approved prompt (French, exact validated wording):**
```text
Avant de finaliser le rapport, vérifie que les calculs de précision et de rappel correspondent bien à nos matrices de confusion. Vérifie aussi que les fonctions refusent des données incorrectes, par exemple des probabilités inférieures à 0 ou supérieures à 1. Explique simplement les erreurs trouvées, leurs corrections et les limites des intervalles calculés, sans refaire les entraînements ni utiliser le test final.
```

**English summary:** Reconcile threshold metrics with confusion counts, reject invalid metric inputs, and explain the corrections and conditional interval limits without new fits or final-test use.

**Response and verification:** the legacy metric helper accepts probabilities outside [0,1] and incorrect target/array formats; a two-dimensional example produces accuracy 2.0. The strict wrapper rejects these inputs and matches scikit-learn and the original valid-input results over 245 fixture checks. The final review also reconciled all supplied threshold-table metrics with their confusion counts and recomputed means/sample SDs from the five fold records.

**Decision and evidence:** use the strict wrapper for independent metric reuse and the conditional uncertainty entry point. The current OOF loader already validates the original measured predictions, so the invalid-input example is not evidence that the measured scores are wrong. Mean-fold AP (0.242181) and pooled AP (0.241647) are labelled separately. The 1,000-repetition intervals hold the models, candidate, threshold and strata fixed; they omit refitting, split variation, overlapping-training dependence and selection optimism. See audit A6 and results/policy_review/approved_prompt_review.json. No model was refitted and no final-test data were evaluated.

## Post-defence follow-up — written clarification, 11 December 2026

Anaïs supplied the instructor feedback in the shared project conversation. The project work and final report remain joint. This follow-up extends the existing final-stage review rather than creating a fabricated historical prompt.

**Exact excerpts of the revision request (French):**
```text
pour le rendu final, il faut bien qu'on justifie pourquoi on a decidé de prioriser le recal plutot que la precision
```
```text
aussi le moment ou j'ai dit a l'oral 200% pour l'accuracy en bug faudrait bien l'expliquer
```

**Request summary:** use the actual presented PowerPoint and retain the initial speaking script. Explain the illustrative recall objective and its false-alert burden, describe class composition using minority/total and majority/minority coefficients, disclose AI tasks and explain the synthetic matrix-input accuracy failure.

**Recorded response and scope:** revise the written report without changing frozen source, models, thresholds, notebook outputs or numeric experiment records. Retain the supplied presentation byte for byte as the oral record. Reproduce audit A6 on synthetic inputs and check the strict guard; reconcile the final aggregates through the existing read-only verifier. No new test-driven tuning or financial cost assumption is introduced.

**Additional AI-use disclosure:** the team reported using Claude for formatting oral-support material, including an alternative document with speaking times. Its original prompts were not supplied in this conversation and are not reconstructed as exact quotations. The team requested retention of the initial ChatGPT-assisted script instead. The actually presented PowerPoint is preserved as supplied; its upload alone does not establish who authored every slide. ChatGPT's contribution covers protocol and code drafts, explanations, checks, report revisions and oral preparation as recorded above.

## Final editorial follow-up — 22 December 2026

The shared conversation requested first-person report wording, less repeated execution provenance, shorter traceability details, readable model labels and a closer view of the calibration points. It also requested removal or cleaning of obsolete publishing notes and consistent identification of the main technical audit cases. This is a presentation and documentation revision using recorded aggregate results; the model choices, thresholds, source used for fitting, notebook outputs and numeric scores are preserved. The report retains disclosure of ChatGPT and Claude assistance.

The final wording review also requested an explicit account of the first Linux test evaluation and its Windows reproduction, removal of ambiguous independent-result wording, disclosure of the gender-related limitation, and a report reference to the reproducible figure-rendering script. These clarifications do not introduce new evaluation data, model selection or a fairness experiment.
