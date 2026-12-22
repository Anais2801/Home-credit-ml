# Home Credit — predicting payment difficulties
Anaïs Berkowicz and Clémence Morin · ESILV A4 · 2026–2027

**Project repository:** https://github.com/Anais2801/Home-credit-ml

We compare logistic regression, Random Forest, CatBoost and fixed voting combinations on the labelled Home Credit application table. Our objective is to rank payment-difficulty risk and examine the trade-off between detected cases and false alerts.

## Main result

The selected CatBoost depth-6 pipeline achieves final-test ROC-AUC **0.762470**, compared with **0.749060** for the original logistic reference. The paired difference is **0.013411**, with a nominal conditional 95% interval **[0.010423, 0.016317]**. At the threshold fixed during development, CatBoost detects **65.66%** of positive cases, with **17.92%** precision and **29.57%** of applications flagged.

The final test contains 61,503 applications and was excluded from development model and threshold selection. It has now been evaluated. These results do not authorise further tuning on that test, and the threshold is an illustrative operating point rather than a validated lending policy.

## Report and presentation

- `report/Rendu4_Berkowicz_Morin.pdf`: final English report; the matching `.tex` file is its editable LaTeX source.
- `report/figures/`: readable report views drawn from saved aggregate results. Recreate them with `python report/render_report_figures.py`; the original notebook exports remain under `results/`.
- `presentation/Soutenance_Berkowicz_Morin.pptx`: the PowerPoint actually presented on 11 December.
- `presentation/Script_Soutenance_10min.pdf`: the initial speaking script. The slide outline and code-QA files are preparation material.
- `ai_governance/`: contributions, critical AI interactions and the error audit, including code and evidence for the corrections.

## Reproduce the workflow

Our final run used Windows 11 and Python 3.13.7. Install the exact direct dependencies:

```powershell
python -m pip install -r requirements.txt
```

Obtain `application_train.csv` and `HomeCredit_columns_description.csv` from the [Home Credit Default Risk dataset](https://www.kaggle.com/competitions/home-credit-default-risk) and place them in `data/raw/`. Raw data, individual predictions and fitted models are not distributed in this repository. Select the corresponding Python environment when opening the notebooks.

| Notebook | Purpose |
| --- | --- |
| 01_exploration | Source checks, fixed split, data quality and development exploration |
| 02_baseline | Constant and original logistic development cross-validation |
| 03_automl_v01 | Four-configuration bounded search, 20 fits |
| 04_model_development | Eight complete pipelines, 40 fold fits with checkpoints |
| 05_ensemble_evaluation | Aligned OOF voting, thresholds and probability diagnostics |
| 06_final_evaluation | Fixed final refits, held-out evaluation and 2,000 conditional bootstrap resamples |

For the final protocol alone, notebook 06 can restore the original split identifiers from the identical raw source without rerunning the earlier model search. It saves each completed fit and reuses compatible checkpoints. A source, partition, dependency or protocol mismatch is rejected. Detailed final-run instructions are in `STEP4_README.md`.

## Results and verification

The final test was first evaluated on 8 December in a Linux run executed with ChatGPT, retained in `results/final/runs/8fc1a57f00ccdff3/`. Our Windows run on 9 December reproduced the same fixed protocol and is retained in `results/final/runs/cd613bc7b996042b/`. The report uses the Windows results. The same held-out sample was evaluated twice; these are not independent validation samples, and no model or threshold was retuned between runs.

`results/final/protocol.json` records the fixed choices, and `active_run.json` identifies the report's run. Saved checks reconcile source identities, execution order, notebook outputs and aggregate metrics. `delivery_manifest.json` lists SHA-256 digests of project files, excluding itself. The public review supports recorded consistency; it is not a new independent score recomputation from applicant-level predictions.

The uncertainty intervals condition on fitted models, the split and observed class counts. They omit refitting variability, population drift and subgroup guarantees. The report discusses false-alert burden, missing data, opaque external scores and fairness limits.

## AI assistance

ChatGPT assisted with protocol and code drafts, explanations, checks, document preparation and the earlier reference execution. Claude helped format oral-support material. We disclose these tasks and the verified corrections in the governance files. Both authors remain responsible for understanding and explaining the submitted work. Historical reports and development-stage notes describe the project at their original stage.
