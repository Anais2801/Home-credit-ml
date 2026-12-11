# Contributions and shared work

**Anaïs Berkowicz and Clémence Morin — updated 9 December 2026**

Earlier-stage evidence below is historical. The final-stage record at the end supersedes earlier statements that the final test had not been evaluated.

## Joint milestone-3 work

We met and carried out this stage together: executing notebooks 04 and 05, following the completed and cached folds, comparing the candidate pipelines, interpreting the ensemble and threshold results, and preparing the report. Messages were sent through one shared conversation; the account name is not an allocation of authorship. We both participate in decisions and document review.

The module contacts below organise follow-up and oral preparation. They do not imply that one student completed a module alone. Both authors are responsible for explaining the complete pipeline.

| Technical module | Follow-up contact | Shared work and evidence |
| --- | --- | --- |
| 1. Data quality and preparation | Anaïs Berkowicz | Dataset dictionary, missingness, fixed cleaning and split review; notebook 01 and quality records |
| 2. Baseline and bounded search | Clémence Morin | Pipeline and metrics review, local reproduction and initial model search; notebooks 02–03 and saved CV tables |
| 3. Features and advanced models | Anaïs Berkowicz | Joint feature/weight/selection comparisons, Random Forest and CatBoost experiment review; notebook 04 and 40 fold records |
| 4. Evaluation and reporting | Clémence Morin | Joint soft-voting, threshold and probability-diagnostic interpretation, report preparation; notebook 05 and evaluation records |

## Recorded progression

| Stage | Contribution and evidence |
| --- | --- |
| Initial setup and baseline | Anaïs supplied Windows outputs, placed raw files, ran the initial notebooks and corrected the duplicate repository structure. Anaïs stated that Clémence worked alongside her on understanding the data and checking the documents. |
| Independent-machine reproduction | Clémence identified herself in the shared conversation, retrieved the repository and ran the notebooks on her machine, including the 20-fit notebook-03 search. The supplied push log confirms publication up to commit `ca2afcc`; this is not a claim that the current milestone-3 update has been pushed. |
| Milestone 3 | Both authors state that they met and worked together on the notebooks and this stage. The supplied execution records cover eight configurations, 40 completed CV fits and the subsequent OOF evaluation without new fits. Both discussed the leading CatBoost result and its threshold trade-off. |
| Course requirement | The team confirmed that CatBoost was not taught in their machine-learning course or TDs. The report explains the selected implementation and cites the original paper. |
| Documentation review | Both authors requested an up-to-date report and governance record. AI-assisted review reconciled aggregate tables, source hashes and execution records; the authors review the resulting interpretations and individual oral explanations. |

## Assistance and evidence boundaries

ChatGPT assisted with implementation drafts, environment/Git guidance, result explanations, documentation, report preparation and consistency checks. Successful execution is evidence that the recorded workflow ran; it does not establish that each author independently wrote every line. The final responsibility for the submitted code and scientific claims belongs to both authors.

Current saved outputs use Windows 11 and Python 3.13.7. The earlier baseline reference, later local reproduction and milestone-3 fit timings are distinct execution records. They are identified separately rather than attributed to an invented individual run. No final-test evaluation or production model fit is claimed.

The audit identifies whether an issue was raised by the team or found during AI-assisted review. Follow-up contacts are assigned for explanation and verification; they are not retroactive claims of who originally discovered an error. Historical-data joins and a final-test uncertainty analysis have not been completed in this stage.

## Attributed final-review entries

The shared session explicitly adopted the two final-verification formulations on 5 December 2026. P5 is attributed to Anaïs (cleaning and repeated-use checks) and P6 to Clémence (metric validation and interpretation). The corresponding analytical explanations appear in AI_AUDIT.md. These entries were prepared with ChatGPT drafting assistance, which is disclosed. Their current date, actual verification scope and original discovery sources are preserved; they are not represented as historical prompts independently written or bugs independently discovered by the students.

Both authors remain responsible for reviewing and explaining the entries and the complete pipeline. The four technical modules are distributed across the pair, two follow-up contacts each; the project-specific LAB5 permits and encourages pairs.

## Additional local execution evidence

The shared session supplied the completed 1,000-repetition conditional OOF bootstrap output on 5 December. It reuses recorded predictions without refitting and reports that final-test data were not loaded. All six displayed metrics are integrated with their conditional scope and six-decimal display precision. The active speaker was not separately identified for this command, so no additional individual execution attribution is inferred. The team confirmed milestone-3 submission on Sunday 6 December 2026. The attributed AI-assisted final-review explanations are recorded above and in the two governance logs.

## Milestone 4 — final evaluation and oral preparation, 8 December

Both authors authorised continuation of the shared project. The team specified approximately ten minutes for the presentation and raised the need to begin computation early because previous cells were slow. The final work therefore uses two substantive development-only refits with per-model checkpoints, rather than a new 40-fit search.

Accountability for the four modules remains shared in practice, with Anaïs responsible for explaining data preparation and advanced model development, and Clémence responsible for explaining the baseline/search and evaluation/reporting. This is a division of oral and technical responsibility, not a claim that either independently wrote all code. The original proposed slide allocation was subsequently revised: the retained script allocates slides 1–5 to Anaïs and 6–10 to Clémence. Each also prepares the required individual code walkthrough.

ChatGPT drafted the new helper and notebook, ran pre-evaluation software checks, verified the original data and split identities, froze the final protocol, and executed the final Linux/Python 3.12.16 reference. It generated the aggregate figures, report and presentation materials. The final model fits and test scores are actual execution evidence; they are not attributed to an unperformed independent student run. No new student-machine reproduction, oral rehearsal or submission is claimed at preparation time.

The final test was evaluated after the freeze on 8 December. Historical notebooks and helper sources remain unchanged. The team must review the new materials, reproduce as desired on its own machine, and explain the final metrics and limitations personally. The final-stage archive and report are prepared; the group number is still unknown.

## Windows final execution received and verified — 9 December 2026

The shared team session supplied the saved notebook 06 and original run folder `cd613bc7b996042b`. The recorded environment is Windows 11/Python 3.13.7. All six code cells executed without a recorded error; completed fits preceded final-test evaluation. Logistic training took 181.58 seconds and CatBoost 519.67 seconds. The session did not separately identify the operator for this upload, so no additional individual execution attribution is inferred.

The final report and presentation now use these supplied Windows aggregates and the team's original PNG exports. All four PNGs match the notebook-embedded images byte for byte. The earlier Linux reference remains separate. These executions use the same reserved test and fixed choices, not two independent test samples. The slight logistic numerical differences are retained rather than merged into the earlier run.

ChatGPT performed consistency checks and editorial updates to the report, slides and governance. Notebook code, actual execution counts and saved outputs are preserved; stale Linux execution narrative and metadata were corrected. The private fitted models and individual probabilities were not supplied for an independent recomputation of ranking scores. Personal oral preparation, the final GitHub push and Moodle submission are not established by this file receipt.

## Stage-4 requests and shared work

The stage-4 requests are recorded concisely in PROMPT_LOG.md: Anaïs for preparation, fixed final training and checkpoints; Clémence for interpreting and reconciling results and updating final documents. The journal summarises these requests alongside original message excerpts. Project decisions and work remain shared. Execution evidence is the supplied Windows notebook and results folder.

## Post-defence documentation review — 11 December 2026

Anaïs relayed the teacher's feedback in the shared conversation and supplied the actual presented PowerPoint and oral-script document. The written report now clarifies the recall objective, false-alert burden, measured class coefficients, AI assistance and the synthetic accuracy-2.0 error. The team chose to retain the initial speaking script rather than the alternative formatted oral document. Claude's formatting assistance for oral-support material is disclosed in the prompt log and report. ChatGPT performed the documentation revision and consistency review. No independent new student test execution or authorship is inferred from this editorial work. The original notebook outputs, fitted-model choices and thresholds are preserved.
