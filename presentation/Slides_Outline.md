# Editable ten-minute presentation

https://chatgpt.com/space/page_de20ac999e58819186470333d71c9f14

Updated 9 December 2026 with the team Windows run cd613bc7b996042b. Export a PowerPoint (.pptx) from the presentation menu; save as PDF in PowerPoint if needed.

## 1. Home Credit — Predicting payment difficulties
Anaïs · 0:00–0:25

From a logistic baseline to a frozen final evaluation

- Introduce both authors and the application-date prediction question.
- The final results now use the reserved internal test, separate from the Kaggle competition test.

Source: Team experiment, notebooks 01–06

## 2. Only 8% of applications are positive
Anaïs · 0:25–1:15

A high accuracy can hide almost no detection

- TARGET=1 identifies payment difficulties under the dataset definition.
- 307,511 labelled applications, 120 original predictors after excluding ID and target.
- An always-negative rule achieves 91.93% development accuracy and zero recall.

Source: Notebook 01 and results/development_target.csv

## 3. Cleaning preserves information for training
Anaïs · 1:15–2:00

Fixed row rules are separated from learned transformations

- Data cleaning is fixed and row-wise. Medians, scaling and selection are learned inside each training fold.
- The original cleaner must be applied once to raw inputs, as in the fitted pipelines. A repeated-cleaning defect was documented.

Source: Notebook 01, src/preprocessing.py and AI audit A5

## 4. Development chooses, the final test evaluates
Anaïs · 2:00–2:55

The same five development folds compare complete pipelines

- 80% development: 246,008 applications. 20% internal final test: 61,503.
- Development uses five stratified folds, seed 42. Each OOF prediction is produced without training on that fold.
- All candidates share the same folds. Learned preprocessing stays inside the fit.
- The final test is evaluated only after choices are fixed.

Source: Notebooks 01–06 and results/final/protocol.json

## 5. CatBoost leads the development comparison
Anaïs · 2:55–4:00

Eight pipelines and two fixed voting combinations

- The full comparison used 40 fits for eight configurations. Voting reuses aligned OOF probabilities.
- Engineered features improve the logistic result modestly. Class weighting raises recall at 0.5 but worsens probability quality.
- CatBoost is our outside-course algorithm. This implementation uses Plain boosting, native categories and missing numerical values.
- These are complete-pipeline comparisons and development-selected scores.

Source: Notebooks 04–05, model_cv_summary.csv and ensemble_cv_summary.csv

## 6. We froze two models before opening the test
Anaïs · 4:00–5:00

No new search or threshold tuning on final outcomes

- Refit the original logistic pipeline and the selected CatBoost pipeline on all development rows. The constant prior is a sanity reference.
- CatBoost settings are depth 6, 250 iterations, learning rate 0.05, Plain boosting, seed 42.
- The development-selected CatBoost threshold is 0.089137, chosen for an illustrative 65% OOF recall.
- Each completed model is saved. The team Windows run took 181.58 seconds for LR and 519.67 seconds for CatBoost. The earlier Linux reference is retained separately.
- Pass to Clémence for the independent final results.

Source: results/final/protocol.json, freeze_record.json and training_complete.json

## 7. CatBoost improves ranking on the reserved test
Clémence · 5:00–6:20

61,503 applications · 4,965 positive cases

- The test was not used to select this candidate, its hyperparameters or its threshold.
- AUC measures ranking, not the percentage of correctly classified applicants.
- Compare model differences using the paired interval rather than overlapping marginal intervals.
- Intervals are conditional on fitted models and observed class counts. They omit refitting variability and population drift.

Source: Team Windows notebook 06, run cd613bc7b996042b: ranking_scores.csv, metrics_with_ci.csv and paired_comparison_ci.csv

## 8. More detection comes with many false alerts
Clémence · 6:20–7:50

Final-test behaviour at the threshold frozen from development

- A threshold of 0.5 finds very few positive applications because the positive class is rare and predicted risks are usually low.
- Lowering the frozen threshold improves detection, but most alerts are false positives.
- CatBoost flags 1,255 fewer applications than logistic at their respective preselected thresholds, with similar observed recall. This is descriptive, not an equal-recall test.
- There is no validated business cost model. Treat this as a risk flag, not an automatic lending decision.

Source: Team Windows notebook 06 and results/final/runs/cd613bc7b996042b/operating_points.csv

## 9. External scores dominate model importance
Clémence · 7:50–8:45

Development-trained CatBoost, PredictionValuesChange

- These importance values are calculated from the development-trained model, not chosen from test labels.
- External score provenance is limited in the supplied dictionary. Dependence on them limits transparency and transferability.
- Correlated fields can share importance. We did not perform a full SHAP, subgroup fairness or prospective validation study.

Source: Team Windows catboost_training_importance.csv; https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_get_feature_importance

## 10. A stronger risk ranking, with clear limits
Clémence · 8:45–10:00

The fixed final test supports improvement over the original baseline

- Summarise the independent AUC gain and the threshold trade-off.
- Only the application table was used. Historical joins, future cohorts and decision costs remain untested.
- Both authors worked together on the project. ChatGPT helped draft code, explanations and documents. The team supplied the final Windows notebook and original results; the report now uses those outputs. The earlier assisted Linux run remains separate, on the same test.
- Mention two real audit examples: repeated cleaning loses a flag, and malformed metric inputs can produce invalid accuracy. Valid original CV scores were not shown to be wrong.
- Each author must explain the code and the evidence. End with what is supported, not a claim of deployment readiness.

Source: AI_AUDIT.md, CONTRIBUTIONS.md and final evaluation records