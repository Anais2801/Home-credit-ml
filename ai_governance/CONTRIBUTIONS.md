# Contributions and shared work

**Anaïs Berkowicz and Clémence Morin — updated 5 December 2026**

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
