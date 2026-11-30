# Home Credit - Machine Learning

Anaïs Berkowicz (Anais2801) and Clémence Morin - ESILV 2026.

## Question

Can machine learning improve the detection of applicants with payment difficulties compared with a logistic regression baseline, while maintaining a useful precision-recall trade-off?

## Start here in VS Code (Windows)

The team reported that `py --version` finds Python 3.13.7; `python` invokes the Microsoft Store alias. Create the project environment using the working launcher. Run all commands from the project root, which contains `requirements.txt`.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

There is no need to activate a PowerShell script. Install the Microsoft Python and Jupyter extensions in VS Code. Open `notebooks/01_exploration.ipynb`, choose **Select Kernel > Python Environments > .venv**, and run cells in order. Then open `02_baseline.ipynb` with the same kernel.

## Inputs and outputs

Place these unmodified files in `data/raw/` on each computer:

- application_train.csv
- HomeCredit_columns_description.csv

The notebooks create:

- `data/splits/`: deterministic development/final-test identifiers and a source fingerprint.
- `data/processed/`: individual out-of-fold predictions.
- `results/`: aggregate development statistics, five-fold CV metrics, environment information and figures.

Raw data, split IDs and individual predictions remain local and are excluded from Git. Aggregate results are tracked. The final internal test is reserved, not evaluated by these notebooks. `application_test.csv` from Kaggle is a separate unlabelled file for later predictions.

## Notebook contents

1. `01_exploration.ipynb`: validate the input, read the dictionary, reserve a stratified 20% final test, explore the remaining 80%, check special values and explain the initial cleaning rules.
2. `02_baseline.ipynb`: compare the constant reference and an unweighted logistic regression on the same five development folds. Median imputation, scaling and encoding are fitted separately inside each training fold. Class metrics initially use threshold 0.5.

`src/preprocessing.py` contains fixed row-wise cleaning rules shared by the two notebooks. These rules do not learn statistics from other rows.

## Reproducibility

`requirements.txt` pins the direct analysis dependencies and notebook kernel package. The reference execution uses Python 3.12.14; the student's reported environment is Windows/Python 3.13.7. Reproduce locally before submission and retain the generated environment record. Do not claim a Windows run until it has actually succeeded.

## Progress and human review

AI-assisted code, explanations and reference outputs are provided. Students should run, inspect and explain the code, then update their actual contributions. See `ai_governance/` for recorded interactions and review status. Reference results are not independently reproduced team results.

The next experiments are class weighting, development-only threshold selection, missingness indicators, feature selection within CV, small hyperparameter searches, tree/ensemble comparisons and then historical features. No final model has been selected.
