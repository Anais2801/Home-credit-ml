# Home Credit: payment-difficulty classification

**Anaïs Berkowicz and Clémence Morin — ESILV A4, Machine Learning, 2026–2027**

## Milestone 3 status

The authors met and worked together on notebook execution, model comparison, interpretation and report preparation for this stage. Five notebooks contain saved execution outputs; the eight milestone-3 configurations completed all 40 development fits. The depth-6 CatBoost pipeline leads the tested candidates with mean five-fold ROC-AUC **0.759378** and AP **0.242181**. Two equal-weight soft-voting combinations did not improve these observed scores.

The development-selected CatBoost threshold **0.08913700115305918** reaches 65% pooled development recall with 17.70% precision and 72,942 alerts (29.65%). This is a provisional illustrative operating point, not a validated lending policy. The 61,503-application internal final test has not been evaluated. These development comparisons include selection optimism.

The English report is `report/Rendu3_Berkowicz_Morin.pdf`; its LaTeX source is included. Milestone-1 and milestone-2 reports are retained as historical deliverables. The team confirmed the milestone-3 submission date as **Sunday 6 December 2026**; this replaces the earlier inferred 11 December date. The group number is not yet available. The final presentation is planned for 11 December; any separate final-upload cutoff must be checked with the teacher.

## Reproduce the workflow

1. Open this repository root in VS Code. Use Python **3.13.7**; create and select a local virtual environment.
2. Install the pinned packages: `python -m pip install -r requirements.txt`.
3. Obtain `application_train.csv` and `HomeCredit_columns_description.csv` from the [Home Credit Default Risk dataset](https://www.kaggle.com/competitions/home-credit-default-risk/data). Place the original files in `data/raw/`. Do not edit the source CSV in a spreadsheet.
4. Run notebooks **01 → 02 → 03 → 04 → 05** in order. Select the same Python environment as their kernel. Save the notebooks after execution.
5. Notebook 01 creates the split manifest, IDs and row-cleaned development export locally. The training notebooks use raw development rows and apply fixed cleaning once. Do not feed the already-cleaned export into the original cleaning pipeline; audit A5 documents this re-use hazard.
6. Notebook 04 performs eight configurations × five folds. Completed fold checkpoints are local under `data/processed/step3_cache/`. A partially computed fold must restart; an already completed compatible fold can be reused. Context checks cover the data, executed source, settings and environment.
7. Notebook 05 requires those local OOF files and validates their IDs, folds and recorded metrics. A Git clone or this delivery archive alone does not include them. Restore your own matching local cache or complete notebook 04 before rerunning 05.

Data, identifiers, individual predictions and checkpoints are excluded from Git and this archive. Saved aggregate CSVs, figures, run metadata and executed notebook outputs remain available for inspection. Keep your existing local `data/` and `.venv/` when applying the update.

## Repository map

| Location | Content |
| --- | --- |
| `notebooks/01_exploration.ipynb` | Data validation, fixed cleaning, development exploration and reserved split |
| `notebooks/02_baseline.ipynb` | Constant reference and unweighted logistic baseline |
| `notebooks/03_automl_v01.ipynb` | Four-configuration bounded GridSearchCV; no final refit |
| `notebooks/04_model_development.ipynb` | Feature ablations, selection, weighting, Random Forest and CatBoost |
| `notebooks/05_ensemble_evaluation.ipynb` | Verified OOF soft voting, thresholds and probability diagnostics; no fits |
| `src/` | Exact helper source used by the recorded experiments |
| `results/step3/` | Per-fold and aggregate model results plus original exported figures |
| `results/step3/evaluation/` | Ensemble, threshold, reliability and provisional-proposal records |
| `report/` | Reports 1–3 and milestone-3 LaTeX source |
| `ai_governance/` | Contributions, technical interaction summaries and evidence-based audits |

## Validation and limitations

The review checked all 36 saved code cells across five notebooks: every cell has an execution count and no saved error. Aggregate arithmetic, fold correspondence and source fingerprints agree across recorded files (813 consistency checks). This archive does not contain individual OOF files; their values were checked by the team's locally executed notebook 05, not independently recomputed from missing data during packaging.

The documentation update preserves every executed code cell and saved output, the three executed helper files byte-for-byte, and all supplied PNG figures. It does not fit a model or evaluate the final test. The additional audit script reproduces a cleaning re-use pitfall on explicitly synthetic rows; it does not alter the recorded pipeline.

All reported model scores are development results. Fold SDs are not confidence intervals. The recall target was chosen during development and has no supplied business-cost justification. Cross-validation is stratified, not temporal; performance across future applicants, institutions and demographic groups has not been established.

AI-assisted implementation and documentation are disclosed in `ai_governance/`. The revised log distinguishes genuine request excerpts from summaries. It includes the two AI-assisted final-review formulations adopted in the shared session and their attributed audit explanations, preserving the team's shared work and the true review scope.

## Completed conditional uncertainty supplement

The team supplied the successful local 1,000-repetition terminal output. Mean-fold AUC is 0.759378 with nominal conditional bounds [0.755994, 0.762977]. At the fixed proposed threshold, pooled recall is 0.650000 with bounds [0.643050, 0.656898], and precision is 0.176976 with bounds [0.175230, 0.178858]. These are conditional development diagnostics, excluding refitting, alternative splits, dependent training and post-selection uncertainty; they are not final-test intervals. Pooled AP 0.241647 differs from mean-fold AP 0.242181. The updated report includes all six metrics.

The included results/step3/uncertainty/conditional_oof_intervals_reported.csv transcribes the six-decimal terminal display. The original full-precision conditional_oof_intervals.csv and environment JSON remain on the execution computer and were not supplied to the review. Their provenance is recorded explicitly; they are not reconstructed as original execution files. No further bootstrap run is needed to reproduce the already supplied output.
