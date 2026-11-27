# Home Credit Payment Difficulties Prediction

Machine Learning project - ESILV - 2026

## Team

- Anaïs Berkowicz
- Clémence Morin

Group number: not yet confirmed.

## Research question

Can machine learning improve the detection of applicants with payment difficulties compared with a logistic regression baseline, while maintaining a useful precision-recall trade-off?

Anaïs confirmed the research question on 27 November 2026.

## Current status

- Dataset and course/project instructions reviewed with AI assistance.
- Preliminary structural checks performed on the supplied training CSV with AI assistance; team verification is pending.
- Milestone 1 specification drafted in `report/Project_Specification_Berkowicz_Morin.pdf`; team review is pending.
- Anaïs reports that milestone 1 was due on 26 November 2026 and is planned for submission on 27 November 2026. Submission has not been confirmed.
- No training code or model results yet.
- No completed AI error-audit cases yet.

## Project folders

- `ai_governance/`: responsibilities, actual prompts and verified AI error audits.
- `data/raw/`: local copies of original Kaggle files, excluded from Git.
- `notebooks/`: analysis notebooks, to be written.
- `src/`: reusable Python code, to be written.
- `report/`: milestone 1 specification; final report to follow.

## Data

Source: https://www.kaggle.com/competitions/home-credit-default-risk

Place the original `application_train.csv` and `HomeCredit_columns_description.csv` in `data/raw/` on each computer. Do not edit the raw files. Other tables will be added when required. Access and usage are subject to the competition rules.

## Planned evaluation

Reserve a stratified 20% internal final test set and use five-fold stratified cross-validation on the remaining 80%. Fit learned preprocessing and feature selection within training folds. Primary metric: ROC-AUC. Secondary measures: Average Precision, precision, recall, F1, confusion matrices and probability calibration.

## Setup status

Open this folder in VS Code. Initialize the Git repository and publish it privately on GitHub, then invite the other team member. Both students keep a local clone and exchange committed changes through GitHub.

Python dependencies and their exact tested versions will be recorded when implementation starts. This starter folder is not the final Moodle archive.

## AI assistance

ChatGPT assisted with document review, preliminary data checks, planning, specification drafting and starter-file creation. The team remains responsible for checking and understanding all submitted material. See `ai_governance/PROMPT_LOG.md` and `ai_governance/AI_AUDIT.md`.
