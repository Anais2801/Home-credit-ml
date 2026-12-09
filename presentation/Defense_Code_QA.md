# Préparer la défense individuelle et les questions

Ces explications servent à travailler le code réellement présent. Ne récitez pas une réponse dont vous ne comprenez pas les fonctions. La répartition ci-dessous organise la responsabilité orale ; les travaux et décisions restent communs.

## Anaïs — parcours de trois minutes proposé

**0:00–1:00 : préparation.** Ouvrir `src/preprocessing.py`, puis `ApplicationFeatures` dans `src/step3_models.py`. Montrer la copie du DataFrame, la conversion du code d'emploi spécial en NaN et son indicateur. Expliquer pourquoi le pipeline reçoit des données brutes et ne nettoie qu'une fois. Expliquer `TARGET` et `SK_ID_CURR` exclus des prédicteurs.

**1:00–2:00 : variables et apprentissage.** Montrer `_ratio` et une variable construite. Un ratio garde les dénominateurs positifs ; les divisions impossibles deviennent NaN. Le calcul est ligne par ligne, sans cible. À l'inverse, une médiane ou un scaler est estimé sur le seul train du fold. Montrer la composition de la pipeline.

**2:00–3:00 : CatBoost.** Montrer la branche CatBoost de `make_model` : valeurs numériques manquantes conservées, catégories en chaînes, profondeur 6, 250 itérations, taux 0,05, pénalité 5, Plain, seed 42, deux threads. Expliquer que ce sont les réglages choisis avant le test. Comparer forêt (moyenne d'arbres) et boosting (arbres ajoutés successivement).

## Clémence — parcours de trois minutes proposé

**0:00–1:00 : référence et validation.** Montrer le pipeline logistique de `make_model` et les folds du notebook 02/04. `C=1` règle la régularisation ; plus C est petit, plus elle est forte. `fit` apprend sur le train, `predict_proba` renvoie les probabilités. La colonne de la classe positive est contrôlée par `classes_`.

**1:00–2:00 : seuil et métriques.** Ouvrir `src/metric_guardrails.py`. Montrer la vérification des tailles, des classes et des probabilités, puis `operating_point`. Avec TP=3260 et FP=14927, la précision vaut 3260/18187. Avec FN=1705, le rappel vaut 3260/4965. Distinguer classement et classification au seuil.

**2:00–3:00 : protocole final.** Ouvrir `freeze_protocol`, `fit_development`, `evaluate_final`, puis `bootstrap_fixed` dans `src/step4_final.py`. Expliquer le gel des choix, le contrôle des sauvegardes et l'interdiction de charger le test avant la fin des fits. Le bootstrap rééchantillonne les mêmes dossiers pour les deux modèles, sans nouveau fit ni choix de seuil. Il ne couvre pas toute l'incertitude d'apprentissage.

## Questions probables — réponses courtes en anglais

| Question | Réponse à comprendre et pouvoir reformuler |
| --- | --- |
| Why not optimise accuracy? | Only about 8% of applications are positive. Always predicting zero gives about 92% accuracy and no positive detection. |
| What does ROC-AUC measure? | How well the score ranks positive above negative cases across thresholds. It is not classification accuracy. |
| Why report AP too? | Precision-recall behaviour matters with a rare positive class. AP summarises precision over recall changes and depends on prevalence. |
| AP and PR-AUC: same thing? | No. We use average_precision_score. It is not the trapezoidal area under the PR curve. |
| Precision versus recall? | Precision is the positive share among alerts. Recall is the detected share among actual positives. |
| Why is recall poor at 0.5? | Most predicted risks are below 0.5. Very few applications are flagged. A ranking score can be useful while that operating threshold is unsuitable. |
| Why threshold 0.089137? | It was selected on development OOF scores for an illustrative 65% recall target, then frozen before the test. It is not a test-tuned or cost-optimal threshold. |
| Does 65% development recall guarantee 65% test recall? | No. The final model and sample are different. We observed 65.66% on the test without changing the threshold. |
| What is leakage? | Using information unavailable in the intended training or prediction setting, such as fitting imputation on validation rows or selecting a threshold from final-test labels. |
| Why a pipeline? | It keeps learned transformations inside each training fit and applies the same learned preparation at prediction time. |
| Why exclude the ID? | It identifies the row, not an intended application predictor. It must not be used to learn an accidental ordering pattern. |
| Why retain many missing inputs? | Missingness may contain signal. We evaluated pipelines that handle it instead of assuming all highly missing fields are useless. |
| Why scaling for logistic regression? | It makes numeric scales more comparable under the regularisation penalty. Trees do not need the same scaling step. |
| Does class weighting improve probabilities? | Not necessarily. It changes the training objective. Our balanced logistic model raised recall at 0.5 but had much worse Brier score. |
| Is a small train–validation gap enough? | No. A model can fit poorly on both sets. We compare the level of validation performance and the gap together. |
| Why not use the three-model vote? | Its measured development AUC and AP were lower than CatBoost alone. More models do not guarantee better scores. |
| Plain or Ordered CatBoost? | We explicitly used Plain boosting. The paper discusses both. We do not claim that our run used Ordered boosting. |
| Did you use test labels for early stopping? | No. The fixed CatBoost budget was 250 iterations, without an evaluation set for early stopping. |
| Why refit on all development? | Once choices are fixed, all development rows can train the final models. The independent test remains outside the fit. |
| What is a checkpoint? | A saved completed model and its metadata. Compatible completed work can be reused; an interrupted unfinished fit restarts. |
| What happens if a source changes? | Frozen hashes detect the mismatch. We investigate rather than silently mixing new code with old predictions. |
| Why paired bootstrap? | Both models score the same applicants. Resampling the same applicants preserves that dependence for their difference. |
| What stays fixed in your bootstrap? | The trained models, thresholds, split and observed class counts. It does not repeat model selection or training. |
| Are five fold SDs confidence intervals? | No. Folds have overlapping training sets. We report their SD descriptively and use a separate fixed-model test bootstrap. |
| Why do individual AUC intervals overlap although the difference interval is positive? | The scores are paired on the same applicants. The interval for their difference uses that dependence directly. |
| Why is the constant AP interval a point? | Class-stratified resampling fixes prevalence. A constant score has AP equal to that fixed prevalence. |
| Does importance show a causal effect? | No. It describes prediction changes within this fitted model. Correlated inputs can share importance. |
| Is the model fair? | We did not establish subgroup fairness or legal lending suitability. A global AUC and feature importance do not prove either. |
| What if applicant data shift? | Discrimination, calibration, precision and the useful threshold may change. We would need monitoring and new validation data. |
| What if the positive prevalence changes? | Precision, AP and probability calibration can change. If only prevalence changes while class-conditional score distributions stay fixed, AUC can stay similar. |
| What AI mistakes did you actually verify? | Shared histogram bins, mixed result provenance, repeated cleaning losing an indicator, and malformed metric inputs yielding invalid accuracy. Their scope and checks are in the audit. |
| Were the measured CV scores wrong because of the metric bug? | We did not find that. The actual OOF loader already checked valid probability vectors. The bug affected independent malformed-input reuse. |
| Who executed the final reference? | We supplied the completed Windows notebook and original results folder. The report uses that run. An earlier assisted Linux reference is retained separately, on the same test. We remain responsible for understanding the code. |
| Can you improve the model after this test? | Further development needs a new validation plan and new evaluation data. This test is now consumed and must not become a tuning set. |

## Trois calculs à refaire sans aide

1. `3260 / (3260 + 14927)` : précision CatBoost au seuil figé, soit 17,92 %.
2. `3260 / (3260 + 1705)` : rappel, soit 65,66 %.
3. `(3260 + 14927) / 61503` : part d'alertes, soit 29,57 %.

À savoir expliquer : abaisser un seuil ne diminue pas le nombre de positifs prédits et ne diminue pas le rappel sur des scores fixes ; la précision n'est pas forcément monotone. Changer la pondération pendant l'entraînement est différent de changer le seuil après prédiction.

## Vérification personnelle avant vendredi

Chacune ouvre les fonctions de son parcours et explique les entrées, sorties et erreurs possibles à l'autre. Chacune reformule réellement son entrée de prompt et son analyse d'erreur, sans inventer une découverte ou une exécution. La politique évalue une contribution personnelle et la défense, qui ne se déduisent pas d'un ZIP généré. La rédaction assistée et l'adoption commune sont explicitement signalées dans les journaux.

Sources : code du projet et résultats finaux enregistrés ; article CatBoost de Prokhorenkova et al. (2018), documentation scikit-learn 1.8 et CatBoost cités dans le rapport. Les réponses se limitent à l'expérience réalisée.
