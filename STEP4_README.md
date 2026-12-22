# Final evaluation — reproduction guide

The completed Windows run uses Python 3.13.7 and the pinned root requirements. Notebook 06 contains six executed code cells and the saved final outputs. Reading or updating the report does not require rerunning model training.

## From a fresh clone

1. Install `requirements.txt` in a Python environment and select it as the notebook kernel.
2. Obtain the original Kaggle application table and column dictionary and place them in `data/raw/`.
3. Open `notebooks/06_final_evaluation.ipynb` and execute its cells in order. The loader can restore the original stratified split from the identical raw source; notebooks 03–05 do not need to be rerun for this fixed final protocol.

The protocol retains the original logistic pipeline, the development-selected CatBoost depth-6 pipeline and a constant prior. Thresholds, preprocessing and bootstrap settings are fixed before evaluation. The selected CatBoost threshold is 0.08913700115305918, chosen for an illustrative 65% pooled development recall target.

## Checkpoints and computation

Completed fits are saved under `data/processed/final_artifacts/` and reused when their recorded source, split, dependencies and protocol match. An interrupted fit that was not saved must restart. In the recorded Windows run, logistic regression took approximately 182 seconds and CatBoost 520 seconds. The 2,000 bootstrap resamples use fixed predictions without refitting. Existing compatible bootstrap outputs are reused.

Keep the local `data/` directory to preserve checkpoints. Raw applicant data, split identifiers, individual predictions and fitted models are excluded from Git. Public aggregate results are under `results/final/`.

## Interpretation

The report uses the Windows run identified by `results/final/active_run.json`. It reaches ROC-AUC 0.762470 for CatBoost and 0.749060 for logistic regression. The final test was first evaluated on 8 December in the ChatGPT-executed Linux run. The Windows run on 9 December reproduced the same fixed protocol, using the same sample without retuning. These two executions are not independent validation samples.

The test has now been evaluated. A rerun reproduces the fixed experiment; it must not be used to select new models or thresholds. Intervals condition on the trained models and observed class counts. Actual lending costs, temporal robustness and subgroup fairness were not validated.

## Report figures

`python report/render_report_figures.py` redraws the model-comparison labels and the reliability view using the saved CSV aggregates. It performs no fitting or metric recalculation. The original notebook graphs and numeric records remain available under `results/`. Compile the report's `.tex` source from the `report/` directory after creating these views.
