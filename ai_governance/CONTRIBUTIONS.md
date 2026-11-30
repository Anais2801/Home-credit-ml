# Contributions and module ownership

## Current status - 2026-11-27

Anaïs has executed both supplied notebooks locally on Windows using Python 3.13.7 and shared the outputs for review with ChatGPT. This is a recorded execution and inspection contribution; it does not mean that she authored the supplied implementation or independently discovered the histogram flaw. Anaïs clarified that Clémence works alongside her throughout the session, participates in understanding the data, and checks the project documents on her side. This shared work is recorded on the basis of Anaïs's statement; the terminal outputs were supplied through Anaïs's workstation. Module ownership below remains the planned allocation and does not prevent joint work.

## Proposed ownership

This is a work allocation, not a claim that the implementation has been completed. The four technical blocks are split between the two team members.

| Team member | Main technical blocks | Planned tasks | Cross-review |
| --- | --- | --- | --- |
| Anaïs Berkowicz | 1. Data; 3. Advanced experiments | Data dictionary and quality, development EDA, historical aggregations, advanced models, scientific reference and ensembles | Review baseline pipelines, partitions and evaluation |
| Clémence Morin | 2. Baseline; 4. Evaluation | Data splits, preprocessing pipelines, baseline, metrics, thresholds, calibration and uncertainty | Review aggregation joins and advanced experiments |

Both students contribute to the English report, figures, interpretation, reproducibility checks and oral defence.

## Initial setup history (status as recorded at the time)

| Date | Contributor / source | Evidence and status |
| --- | --- | --- |
| 2026-11-27 | Anaïs Berkowicz | Supplied project documents and data; specified the two-person team and VS Code environment; confirmed the research question. |
| 2026-11-27 | ChatGPT assistance | Reviewed supplied documents, ran raw-data checks, drafted a three-page specification and a working roadmap. Team verification is pending. |
| 2026-11-27 | ChatGPT assistance | Prepared starter repository files and Git/VS Code instructions. |
| 2026-11-27 | Anaïs Berkowicz | Reports that both supplied CSV files were placed in data/raw and Git is working in VS Code. GitHub username: Anais2801. First commit not yet confirmed. |
| 2026-11-27 | ChatGPT assistance | Maintains the three governance files from the project conversation; team members review the recorded decisions and verify technical outputs. |

## Execution and verification contributions

| Date | Contributor / source | Work and observed evidence |
| --- | --- | --- |
| 2026-11-27 | Anaïs Berkowicz, guided by ChatGPT | Installed the pinned dependencies and ran `01_exploration.ipynb` in VS Code. Confirmed 307,511 rows, 122 columns, the 219-entry dictionary, and the recorded 246,008 / 61,503 development/final-test split. |
| 2026-11-27 | Anaïs Berkowicz, guided by ChatGPT | Ran missingness checks (67 affected inputs; 41 above 50%), fixed-cleaning assertions (44,143 employment codes; 2 unknown gender codes), and shared the distribution figures and successful shared-bin check. |
| 2026-11-27 | Anaïs Berkowicz, guided by ChatGPT | Ran `02_baseline.ipynb` on the recorded development subset. All five folds completed. Shared the CV summary, ROC/PR curves, confusion matrix and execution-environment JSON. The internal final test was not evaluated. |
| 2026-11-27 | Anaïs Berkowicz, guided by ChatGPT | Approved the revised milestone 1 PDF. Submission itself is not confirmed. Supplied corrected deadlines: 20 November, 27 November, 4 December and 11 December 2026. |
| 2026-11-27 | Anaïs Berkowicz, guided by ChatGPT | Moved the old nested project outside the repository as a backup, verified exclusions for the environment/raw data/split IDs/OOF predictions, and staged the new root structure. Commit and remote push remain to be confirmed. |
| 2026-11-27 | Clémence Morin, as reported by Anaïs | Works alongside Anaïs throughout the guided session, participates in understanding the dataset, and checks the project documents on her side. Shared participation is confirmed by Anaïs's statement; separate code authorship and independent discovery of A1 are not inferred. |
| 2026-11-27 | Anaïs and Clémence | Work jointly on the project; technical outputs are shared through Anaïs's session. The specific source of each implementation, correction and check remains attributed in the logs. |
| 2026-11-27 | ChatGPT assistance | Explained the supplied outputs and updated the governance documents. No independent student authorship or conceptual mastery is inferred from successful execution. |

Local mean CV scores: logistic ROC-AUC 0.7455 (fold SD 0.0033), AP 0.2205 (fold SD 0.0055); constant ROC-AUC 0.5000 and AP 0.0807. At threshold 0.5, pooled logistic predictions yielded TN=225875, FP=273, FN=19628 and TP=232. These are development results, not final-test scores. See the notebooks and generated CSV/JSON outputs for the full records.


## AI-assisted preparation and subsequent reproduction

| Contributor / source | Files or work | Verification / status |
| --- | --- | --- |
| Anaïs Berkowicz | Reported Windows/Python launcher behaviour (Python 3.13.7 via `py`) and ran both supplied notebooks. | Local execution completed; outputs shared for review. |
| ChatGPT assistance | `notebooks/01_exploration.ipynb`, `notebooks/02_baseline.ipynb`, `src/preprocessing.py`, `requirements.txt`, setup instructions. | Reference Python execution and notebook-format validation; see results and audit. |
| ChatGPT assistance | Detected and corrected class-specific histogram bin boundaries in the draft EDA. | Reference assertions and regenerated figure; Anaïs reproduced the corrected cell locally. Independent student discovery is not claimed; a student-written explanation remains pending. |

No original implementation authorship or oral-defence readiness is inferred from execution. Each student must understand the assigned modules and record actual explanations, edits and checks. Add commit identifiers once they exist; do not invent them.
