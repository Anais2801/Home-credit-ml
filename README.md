# Home Credit — final project
Anaïs Berkowicz and Clémence Morin · ESILV A4 · 2026–2027

Predict payment difficulties from the labelled application table. The project compares complete logistic, forest and CatBoost pipelines with a fixed validation boundary.

## Current final result
The development-selected CatBoost depth-6 pipeline achieves final-test ROC-AUC **0.762470** versus **0.749060** for the original logistic reference. Paired difference **0.013411**, nominal conditional 95% interval **[0.010423, 0.016317]**. Its frozen development threshold 0.089137 gives 65.66% final recall and 17.92% precision, with 29.57% of applications flagged.

The 61,503-row internal final test was first evaluated under the frozen protocol on 8 December, then the team reproduced that same workflow on Windows on 9 December. The Windows run is the report basis. Both runs use the same test, without new model selection. It is now consumed. It is not the unlabelled Kaggle competition test. No test-driven tuning is authorised by a rerun.

## Reproduce
Use Python 3.13.7 for the team's Windows environment or the documented Linux/Python 3.12.16 reference. Install the pinned root requirements and select that virtual environment in VS Code.
```powershell
python -m pip install -r requirements.txt
```
Put the original Kaggle `application_train.csv` and dictionary in `data/raw/`. Data are not distributed. Start with notebook 01 for the development study. For the frozen final evaluation alone, run **notebook 06** directly: it can restore the original split IDs from the identical raw source without rerunning the 40-fit comparison. Existing local data and checkpoints should be retained.

| Notebook | Purpose |
| --- | --- |
| 01_exploration | Source, original split, quality and development exploration |
| 02_baseline | Constant and original logistic development CV |
| 03_automl_v01 | Four-configuration bounded search, 20 fits |
| 04_model_development | Eight complete pipelines, 40 fold fits with checkpoints |
| 05_ensemble_evaluation | Aligned OOF voting, thresholds and probability diagnostics |
| 06_final_evaluation | Frozen refit, held-out evaluation and 2,000 conditional bootstrap resamples |

Notebook 06 checkpoints each completed model. Only the original logistic and selected CatBoost pipelines need substantive final fits, plus an immediate constant prior. It saves private individual artifacts under ignored `data/`, aggregates under `results/final/`. A source, partition, dependency or protocol mismatch is rejected rather than silently mixed into a cached run.

## Outputs and interpretation
- `report/Rendu4_Berkowicz_Morin.pdf`: comprehensive final English report and LaTeX source.
- `results/final/protocol.json`: choices frozen before test evaluation.
- `results/final/runs/cd613bc7b996042b/`: team-supplied Windows outputs used in the final report.
- `results/final/runs/8fc1a57f00ccdff3/`: earlier assistant-supported Linux reference, retained separately.
- `results/final/active_run.json`: explicit selection of the report execution, with provenance and verification limits.
- `presentation/Soutenance_Berkowicz_Morin.pptx`: the actual presented PowerPoint, preserved unchanged. The folder also contains the initial speaking script, code defence preparation and historical slide outline.
- `ai_governance/`: contributions, genuine prompt evidence and audited flaws.

The team supplied the executed notebook 06 and matching original aggregate exports on 9 December: Windows 11/Python 3.13.7, run cd613bc7b996042b. All six code cells are executed without recorded errors; the four embedded PNGs match the supplied exported images byte for byte. Editorial corrections update stale Linux narrative/metadata only and preserve all supplied code, execution counts and saved outputs.

The earlier assistant-supported Linux/Python 3.12.16 reference remains separately documented. The same reserved test and frozen choices underpin both runs, so this reproduction is not a second independent validation sample. CatBoost aggregate ranking scores agree, while logistic AUC differs by about 0.0000057. The public review checks metadata, arithmetic and notebook consistency; private model and prediction files were not supplied for a new independent score recomputation.

Intervals condition on the trained models, split and observed class counts. They omit refitting variability, population drift and subgroup guarantees. The threshold reflects an illustrative development recall target, not a validated lending-cost optimum. No loan decision policy or fairness claim follows from these scores.

The original development helper bytes, notebook code and saved outputs are retained. The final-stage code uses the strict metric entry point. A separate final_figures.py renderer fixes PR interpolation while preserving frozen scoring-source bytes and all numeric results (audit A7). Governance documents disclose AI drafting and execution support; both students remain responsible for understanding and defending the work.

Detailed French instructions: `STEP4_README.md`. Original stage notes remain historical; their “final test unopened” statements apply to those stages only.

## Written clarification after the 11 December presentation

The final report now explains the illustrative recall objective, its precision and alert-burden cost, measured class-composition coefficients and the synthetic matrix-input case that returned accuracy 2.0. It also details AI assistance. This is a documentation revision: model choices, thresholds, frozen source, notebooks and experiment outputs are unchanged.

The actual presented deck is retained at `presentation/Soutenance_Berkowicz_Morin.pptx`. The initial speaking script remains available with the corrected allocation (Anaïs 1–5, Clémence 6–10), without a timing table.
