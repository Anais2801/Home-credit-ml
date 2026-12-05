# Baseline results — recorded team execution

Updated 5 December 2026 from the supplied executed notebooks and aggregate files.

The original CSV contains 307,511 applications and 122 columns. Excluding the identifier and target gives 120 original inputs. A stratified seed-42 split reserves 61,503 final-test applications and retains 246,008 development applications (19,860 positive; prevalence 8.0729%). The internal final test remains unevaluated.

The baseline loads raw development rows, applies fixed row-wise cleaning once, then fits numeric median imputation/scaling and categorical missing-value handling/one-hot encoding within each training fold. The unweighted logistic reference uses C=1, `liblinear`, maximum 1,000 iterations and seed 42.

| Model | Mean ROC-AUC ± fold SD | Mean AP ± fold SD | Mean precision at 0.5 | Mean recall at 0.5 | Mean Brier |
| --- | --- | --- | --- | --- | --- |
| Constant prior | 0.5000 ± 0.0000 | 0.0807 ± 0.0000 | 0.0000 | 0.0000 | 0.0742 |
| Logistic | 0.745449 ± 0.003261 | 0.220531 ± 0.005487 | 0.4573 | 0.0117 | 0.0688 |

Pooled OOF logistic counts in the supplied execution are **TN=225,874, FP=274, FN=19,628, TP=232**. Pooled precision (232/506 = 0.4585) differs from mean fold precision (0.4573). Older prose described a previous reference execution with FP=273; it is superseded by these local records and must not be mixed with the current run. See audit A2.

The recorded environment is Windows 11 / Python 3.13.7; exact versions are in `baseline_environment.json`. The baseline mean fit-and-predict time is 84.664 seconds per fold for this execution. Notebook 04 reproduced its five AUC scores exactly; its fit-only timing is a different measurement.

The baseline improves ranking but its threshold-0.5 recall is low. Milestone 3 subsequently compares features, weighting, selection, nonlinear models and ensembles. See `Step3_Notes.md` and the milestone-3 report. Probability diagnostics are descriptive; no recalibration or final-test evaluation has been performed.
