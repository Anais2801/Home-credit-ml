# Milestone 3 — development comparison

Anaïs Berkowicz and Clémence Morin worked together on this stage. Updated 5 December 2026.

## Experiment

Eight complete pipelines × five identical stratified development folds = 40 recorded fits. Notebook 04 uses manually enumerated ParameterGrid configurations with fold checkpoints; notebook 03 used GridSearchCV. Preprocessing, L1 ranking and estimator fitting remain within training folds. CatBoost uses native categorical handling, numeric NaNs, Plain boosting, 250 iterations, learning rate 0.05, L2 leaf penalty 5 and depth 4 or 6. The team confirmed CatBoost was not covered in their course.

The eight row-wise features are missing-input count, age in years, income/credit, annuity/income, credit/annuity, employment-duration/age, external-score mean and external-score missing count. Ratios require positive denominators. The L1 selector ranks encoded fields and retains at most 100; it is not guaranteed to select only nonzero coefficients.

## Main findings

- Enriched logistic AUC 0.7486 versus reference 0.7454; AP 0.2272 versus 0.2205.
- L1 ranking retains essentially the same AUC but increases mean fit time from 84.9 to 248.8 seconds.
- Weighting reaches mean recall 0.6792 at 0.5, but precision is 0.1607 and Brier 0.2025. Probability diagnostics show overprediction under the observed prevalence.
- Random Forest depth 18 has AUC 0.7471 and train–validation AUC gap 0.1013; depth 12 has AUC 0.7448 and gap 0.0633.
- CatBoost depth 6 leads: mean ROC-AUC 0.759378, AP 0.242181, Brier 0.0679, train–validation AUC gap 0.0109.
- Equal-weight logistic–CatBoost voting has AUC 0.7573; logistic–forest–CatBoost voting has AUC 0.7568. Neither improves the observed leading AUC/AP/Brier.

The 40 recorded fit durations total 8,203.5 seconds (about 2 h 17 min); this excludes prediction, smoke checks, interruptions and other overhead and is not an end-to-end wall-clock duration. Notebook 05 performs zero new fits.

## Operating-point proposal

CatBoost's exact provisional threshold is **0.08913700115305918**. It reaches 65% pooled development recall: TP=12,909, FP=60,033, FN=6,951, TN=166,115. Precision is 17.70%, F1 0.2782 and alert share 29.65%. At 0.5 it detects only 196 positives and generates 342 alerts. At matched 65% recall it generates 5,143 fewer alerts than the original logistic reference.

The recall target is an illustrative development choice, not a business specification. The threshold is selected and described on the same OOF outcomes; achieved recall is not guaranteed on new data. Means across folds and pooled OOF scores are different aggregations. Fold SD is not a confidence interval. Earlier configuration selection and ensemble component choices used the same folds, so leading scores include selection optimism.

## Next stage

Review and freeze the model, preprocessing, full-precision threshold and evaluation protocol before a final fit on development and a single independent final-test evaluation. Do not choose settings using final-test scores. Report uncertainty, error patterns and generalisation limits separately. No final-test outcomes have been evaluated in notebooks 04–05.

## Completed conditional uncertainty analysis

The team supplied successful terminal output for 1,000 conditional OOF bootstrap repetitions. Mean fold AUC: 0.759378, bounds [0.755994, 0.762977]. Pooled AP: 0.241647, bounds [0.236604, 0.246980]. Pooled Brier: 0.067874, bounds [0.067660, 0.068089]. At the fixed proposed threshold, precision: 0.176976, bounds [0.175230, 0.178858]; recall: 0.650000, bounds [0.643050, 0.656898]; alert share: 0.296503, bounds [0.294787, 0.298210].

These nominal percentile bounds condition on fixed OOF models, fold/class counts and the chosen threshold. They exclude refitting, alternative splits, overlapping-training dependence and post-selection optimism and are not independent generalisation/final-test intervals. AP here is pooled, whereas the main CV table averages AP across folds. Values were transcribed at six decimals from the team's terminal display, not reconstructed as the original full-precision output files. No new model fits occurred.

The report submission date is Sunday 6 December 2026, explicitly confirmed by the team.
