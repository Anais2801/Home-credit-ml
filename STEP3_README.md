# Notebook 04 — completed milestone-3 comparison

The recorded execution completed eight configurations on five shared development folds (40 fits). The report and results/Step3_Notes.md contain the measured interpretation. CatBoost depth 6 leads the observed mean CV AUC; the internal final test remains unevaluated.

Use the root README for installation and notebook execution order. Keep the executed src/preprocessing.py and src/step3_models.py unchanged when reusing the matching local checkpoints. The two added metric/uncertainty modules do not replace those sources.

CatBoost is the confirmed outside-course algorithm. This implementation uses Plain boosting, fixed 250 iterations and native categorical handling; it does not use validation-fold labels for early stopping.
