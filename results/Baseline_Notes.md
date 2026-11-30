# Initial preparation and baseline notes

Date: 27 November 2026. AI-assisted reference execution; independent student reproduction pending.

## Data and split

The supplied training CSV contains 307,511 applications and 122 columns. The identifier is unique and the target is complete. After excluding SK_ID_CURR and TARGET there are 120 candidate inputs.

A stratified 80/20 split with seed 42 reserves 61,503 applications for the final internal test. The development set contains 246,008 applications: 226,148 other cases and 19,860 cases with payment difficulties. Five stratified development folds are used for both references. The internal final test has not been evaluated.

## Preparation

A fixed row-wise rule replaces DAYS_EMPLOYED=365243 with missing data and adds a flag. The development subset contains 44,143 such rows. CODE_GENDER="XNA" is treated as unknown. Raw data remain unchanged. A row-cleaned development CSV is generated under data/processed and excluded from Git.

Missing numeric values are not filled globally before CV. Each training fold learns its own medians and scaling parameters; categorical imputation and encoding are fitted within that fold too. The initial classifier is an unweighted L2 logistic regression with C=1 and the liblinear solver. No hyperparameter search, class weighting, feature selection or threshold optimisation has been performed yet.

## Measured development results

Mean scores across the same five folds. ROC-AUC/AP include fold standard deviations, which are not 95% confidence intervals. Precision, recall and F1 refer to target 1 at threshold 0.5.

| Model | ROC-AUC (mean ± SD) | AP (mean ± SD) | Precision | Recall | F1 | Brier |
| --- | --- | --- | --- | --- | --- | --- |
| constant | 0.5000 ± 0.0000 | 0.0807 ± 0.0000 | 0.0000 | 0.0000 | 0.0000 | 0.0742 |
| logistic | 0.7455 ± 0.0033 | 0.2205 ± 0.0055 | 0.4586 | 0.0117 | 0.0228 | 0.0688 |

The logistic reference improves ranking performance over the constant predictor. Its recall at threshold 0.5 is only about 1.17%, so it detects very few positive cases at that particular operating point. This does not mean the ranking model is useless, but the threshold should not be treated as a validated business decision. Its accuracy is approximately the same as that of the constant reference, demonstrating why accuracy alone is unsuitable for selection here.

The development OOF logistic confusion matrix at threshold 0.5 is TN=225,875, FP=273, FN=19,628 and TP=232. It pools out-of-fold predictions; small differences from fold-averaged precision/F1 are expected.

## Checks performed in the reference run

- All code cells of both notebooks executed sequentially in Python and notebook JSON validated.
- Source fingerprint and saved split identifiers checked.
- No overlap between development and held-out IDs, nor between training/validation rows within a fold.
- Each development row received exactly one OOF prediction.
- Model probability column semantics and probability bounds checked.
- Constant reference ROC-AUC=0.5, AP=validation prevalence and recall=0 verified in every fold.
- Logistic convergence warnings monitored; no such failure was reported.
- Histogram bin-boundary flaw corrected and shared boundaries verified, with visual inspection of regenerated plots.
- Direct pinned package distributions for Windows/Python 3.13 downloaded successfully; this does not constitute executing the notebooks on Windows.

## Limits and next steps

Reference execution used Linux/Python 3.12.14. Interactive Jupyter transport is restricted in the reference environment; notebook code cells were run sequentially in Python instead. The students must reproduce the run in VS Code/Windows/Python 3.13.7, review their assigned modules and record what they actually checked.

Next controlled experiments: class weighting, development-only threshold selection, missingness indicators, L1 selection, small GridSearchCV searches, trees and ensembles. Keep the internal final test closed until comparisons are frozen. Calibration, final uncertainty estimates, scientific-paper-backed advanced modelling and historical features remain to be addressed.
