# Script de soutenance — environ dix minutes

**Répartition proposée : Anaïs, diapositives 1–6 ; Clémence, 7–10.** Les durées indiquées sont des cibles. Répétez à voix haute : pauses, débit et changements de diapositives modifient la durée. Lisez les nombres arrondis ; les tableaux conservent les valeurs précises. Ne présentez pas la référence Linux comme une exécution déjà faite sur votre ordinateur.

Le texte est en anglais simple. Adaptez-le à votre façon de parler après avoir compris chaque phrase. La défense individuelle de code peut être distincte des dix minutes, selon l'organisation de l'enseignante.

## 1 · Project introduction
Anaïs · 0:00–0:25

Hello, we are Anaïs Berkowicz and Clémence Morin. Our project uses Home Credit application data to predict payment difficulties. We wanted to answer two questions: can we improve a simple logistic baseline, and what happens when we try to detect more risky applications? We will show our method, our final test results and the main limits.

## 2 · Data and imbalance
Anaïs · 0:25–1:15

We used the labelled application table, with about three hundred and seven thousand applications. After removing the identifier and the target, we had one hundred and twenty original predictors. We did not add the historical tables.

The main difficulty is class imbalance. Only about eight percent of the applications have the positive label. If we always predict no payment difficulties, we already get almost ninety-two percent accuracy. But we detect none of the positive cases. So accuracy is misleading here. We mainly compare ROC-AUC for ranking, and average precision. Later, we also look at precision and recall for a fixed threshold.

## 3 · Cleaning and missing data
Anaïs · 1:15–2:00

We first explored only the development data. Sixty-seven inputs had missing values, and forty-one were more than half missing. We kept these inputs in our tested pipelines, rather than automatically deleting them.

We also found a special value in employment duration. We replaced it with a missing value and kept a separate indicator. Unknown gender codes were treated as missing too.

Fixed cleaning rules work on each row. However, medians and scaling must be learned from the training data only. This distinction is important because using validation data to prepare training would leak information into the model.

## 4 · Validation design
Anaïs · 2:00–2:55

We separated the original data into eighty percent development and twenty percent final test. That gives about two hundred and forty-six thousand development applications, and sixty-one thousand five hundred and three test applications.

Inside development, we used five stratified folds, with the same folds for every candidate. Each validation prediction comes from a model that did not train on that fold. Imputation, scaling, encoding and feature selection are fitted inside the training fold.

We used development results to choose the model and the threshold. The reserved test stayed outside those comparisons. We checked the original data fingerprint and the saved split identifiers so that later notebooks used the same experiment.

## 5 · Development comparisons
Anaïs · 2:55–4:00

We started with a logistic baseline. We then added simple features, such as income-to-credit ratios and the mean of the external scores. We also tested feature selection, class weighting, Random Forest and CatBoost. This stage had eight configurations and five folds, so forty fits.

CatBoost depth six had the highest mean development AUC, about zero point seven five nine. The original logistic reference was about zero point seven four five. CatBoost was not covered in our course, so we studied the original paper. Our implementation uses Plain boosting, not Ordered boosting.

Not every change helped. Feature selection gave almost the same logistic AUC but took longer. Class weighting increased recall at threshold zero point five, but worsened probability quality. Averaging logistic and CatBoost probabilities also did not beat CatBoost alone.

## 6 · Frozen final evaluation
Anaïs · 4:00–5:00

Before evaluating the final test, we fixed the choices in a saved protocol. We kept the original logistic pipeline as the reference and selected CatBoost depth six, with two hundred and fifty iterations. We also included a constant probability reference.

We refitted the models using development data only. Each completed fit was saved, so an interruption does not require restarting everything. We did not repeat the forty-fit search.

The CatBoost threshold was already selected from development predictions: about zero point zero eight nine. It aimed for sixty-five percent development recall. We kept it unchanged on the final test. We also fixed the bootstrap method before reading test results. Clémence will now explain what the final evaluation showed.

## 7 · Final ranking results
Clémence · 5:00–6:20

Our reserved test contains sixty-one thousand five hundred and three applications, including four thousand nine hundred and sixty-five positive cases.

The logistic reference reaches an AUC of about zero point seven four nine. CatBoost reaches about zero point seven six two. AUC is a ranking measure. It does not mean that seventy-six percent of applications are correctly classified.

The improvement is about zero point zero one three four. We used the same resampled test applicants for both models, so the comparison is paired. Its ninety-five percent interval stays above zero. Average precision and Brier score also favour CatBoost.

These intervals use two thousand bootstrap resamples, with the trained models and thresholds held fixed. They describe uncertainty for this fitted experiment. They do not include training again on another dataset, changes in the applicant population, or differences between subgroups. We did not change our model choices after seeing these test results.

## 8 · Threshold and alert burden
Clémence · 6:20–7:50

Ranking is only one part of the problem. We also need a threshold to produce an alert.

At zero point five, CatBoost detects only fifty-three positive cases out of almost five thousand. Its recall is just over one percent. The high threshold is therefore not useful if our objective is to detect many payment difficulties.

At the threshold already chosen from development, it detects three thousand two hundred and sixty positive cases. Test recall is about sixty-five point seven percent. But precision is only about eighteen percent. This means that most flagged applications are false alerts.

In total, it flags about eighteen thousand applications, or nearly thirty percent of the test set. Almost fifteen thousand are false positives. So better detection creates a large review burden.

The logistic model, at its own frozen threshold, has similar observed recall and flags about twelve hundred and fifty more applications. We did not adjust either threshold on the test to force matching recall. Without actual costs and operational constraints, we cannot say that our threshold is financially optimal or suitable for automatic loan decisions.

## 9 · Importance and explanation
Clémence · 7:50–8:45

We also inspected which inputs affect the CatBoost predictions. The mean of the external scores has the largest training importance, about thirty-six percent. The credit-to-annuity ratio and individual external scores follow it.

This helps us understand what the model relies on. But importance is not a causal explanation. Correlated variables can share importance, and the data dictionary gives limited information about how the external scores were created. This limits transparency.

We also looked at probability reliability and Brier scores. These checks are useful, but they do not prove perfect calibration for every applicant or every subgroup. We did not fit a new calibration model after looking at the final test.

## 10 · Limits and conclusion
Clémence · 8:45–10:00

To conclude, the final test supports a ranking improvement over our original logistic baseline. The threshold comparison also makes the trade-off clear: detecting about two thirds of positive cases requires many false alerts.

There are still important limits. We only used the application table. We did not validate future applicants, subgroup fairness or real decision costs. The final test has now been used, so further model development would need a new validation plan and new evaluation data.

We worked together on the project and used ChatGPT to help draft code, explanations and documents. We ran the final notebook on our Windows machine too. The report now uses those results and our original graphs. The earlier assisted Linux reference stays separate. Both runs use the same reserved test, so this is not a second independent test.

Our audit includes real issues, such as repeated cleaning losing an indicator and invalid metric inputs producing incorrect values. These checks are recorded, and we preserved the original execution evidence. Our responsibility is to understand and defend the final code and its limits, rather than just report a score.