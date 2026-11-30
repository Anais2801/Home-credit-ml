# AI assistance prompt log

## Status

Update on 2026-11-27: Anaïs has now executed both notebooks locally on Windows/Python 3.13.7 and supplied their outputs. The initial statuses in interaction 1 describe the earlier planning stage. Local reproduction is detailed under interaction 2 below. The two recorded critical interactions are not a claim that the final 4-6 interaction requirement is already met.

This log selects substantive technical exchanges rather than recording every setup question. Summaries are labelled as summaries; quoted prompts preserve the original wording. Verification status is updated as checks are performed.

The detailed brief requires 4-6 critical interactions in total, with participation from every student. For this binôme, aim for 2-3 genuine critical interactions per student.

## Interaction 1 - Project definition, source review and evaluation planning

- Date: 2026-11-27
- Prompt author: Anaïs Berkowicz
- Assistant: ChatGPT
- Materials supplied: three course PDFs, LAB4/LAB5/LAB6, project guidelines (two identical copies), governance policy, the Kaggle competition URL, application_train.csv, the column dictionary and a screenshot of available files.
- Purpose: establish the project scope and consolidate the supplied requirements before implementation.

### Summary of the request

Review the supplied course material, project requirements and Home Credit data; identify deliverables and propose a justified work plan.

### Original prompt (French)

```text
on a un projet a faire pour notre matiere machine learning. je veux que tu nous guide dans le projet en nous disant quoi faire. Le but est de faire un bon projet et de respecter les consignes. je t'envoie tout mes cours de cette matiere, les consignes du projet, ainsi que les lab qui contienne aussi des instruction sur le projet et les differents rendus. Je veux que tu lise attentivement tout les documents et que tu me dise si tu as bien tout pu lire. je t'envoie aussi le lien du kaggle du dataset qu'on a selectionne ainsi que certaines data de ce kaggle(je ne pouvait pas tout te donner c'est trop volumineux, mais je t'envoie aussi un screen des fochier disponible si tu as besoin d'autres chose demande) [https://www.kaggle.com/competitions/home-credit-default-risk](https://www.kaggle.com/competitions/home-credit-default-risk). Pour le projet je ne veux pas avoir a te demander quoi faire je veux que ce soit toi qui me dise directmeent quoi faire sans ne rien oublier. Si il faut faire des choses en plus dit le, si tu as besoin de plus d'information, de screen shot ou autres dis le sans que j'ai besoin de te le demander. En gros je veux que tu sois indépendant et pas que tu attende mon approbation, mes questions ou autre tu dois etre entreprenant.
```

### Material context and subsequent decisions

Anaïs identified the team as Anaïs Berkowicz and Clémence Morin, reported that no implementation or submission had been made, and specified VS Code as the working environment. She subsequently confirmed the proposed research question.

### AI output used or proposed

- Synthesis of the supplied documents and differences between requirements.
- Raw-data structural checks, including row/column counts, class distribution, missingness and the special DAYS_EMPLOYED value.
- Proposed logistic baseline, internal final holdout, stratified CV, metrics, model sequence and module allocation.
- Draft English milestone 1 specification, working guide and starter repository files.

### Human checks and decision status at the initial planning stage

- Research question: confirmed by Anaïs.
- Local setup: Anaïs reports that Git works and the supplied CSV files are stored in data/raw. The first commit is not yet confirmed.
- Independent reproduction of dataset checks: pending.
- Review of the specification by both students: pending.
- Exact Moodle submission rules and adaptation of four-person governance wording to the two-person team: to verify.
- Proposed CatBoost outside-course eligibility: to verify against all teaching actually received.
- No predictive scores were produced; no models have been trained.

### Setup assistance (not counted as a separate critical scientific interaction)

ChatGPT prepared the starter folder, the governance documents, a .gitignore excluding datasets, and VS Code/Git instructions. Anaïs requested simpler commit titles, such as "premier commit", "donnees" and "modele regression".

### Future entries

For each actual high-stakes prompt, record the exact text, author, schema/context, constraints, output used, checks really performed, decision and affected file/commit. Topics may include preprocessing leakage, feature engineering, metric choice and model tuning. Entries must describe real interactions rather than hypothetical prompts.


## Interaction 2 - Start development EDA and the baseline

- Date: 2026-11-27
- Prompt author: Anaïs Berkowicz
- Exact user message: "ok c'est bon on peut continuer les etapes suivantes"
- Additional environment information supplied by Anaïs: `py --version` reports Python 3.13.7, while `python --version` invokes the Microsoft Store alias.

### Constraints carried forward from the project plan

These technical constraints were proposed by the assistant from the supplied requirements and existing project plan; they were not stated verbatim in the short continuation prompt:

- Reserve the final internal test before target-guided EDA and modelling.
- Use a constant reference and logistic baseline on the same five stratified development folds.
- Learn preprocessing within each training fold.
- Use ROC-AUC/AP from probabilities; class metrics initially use threshold 0.5.
- Stop rather than suppress convergence failures.
- Keep personal application identifiers and individual predictions outside the Git repository.

### Outputs provided

- Notebook 01 for source checks, data dictionary, reproducible split, development EDA and row-wise cleaning.
- Notebook 02 for the two references, fold checks, development CV scores and diagnostic curves.
- Shared fixed cleaning function and pinned direct dependencies.
- Windows/VS Code instructions using the working `py` launcher.

### Verification status

Reference execution and resulting aggregate metrics are recorded in `results/`. Code cells are executed sequentially in Python and notebook JSON is validated; interactive Jupyter transport is restricted in the reference environment. Windows/Python 3.13 wheel availability for the pinned direct packages is checked. Anaïs has subsequently completed local notebook execution; the results are recorded below. Anaïs subsequently clarified that Clémence participates alongside her throughout the session, works on understanding the data and verifies the documents on her side. This records shared work on Anaïs's report, without inventing separate execution logs, code authorship or independent discovery of A1.

One actual visualisation flaw was detected in the initial AI draft: histogram groups were assigned independently computed bin boundaries. See A1 in AI_AUDIT.md for the original code, correction and verification. This is an AI-assisted finding, not a claim that a student already found and explained it independently.

### Reference execution result for interaction 2

Both notebooks passed sequential code-cell execution and notebook-format validation. On the five development folds, logistic ROC-AUC was 0.745452 (fold SD 0.003260), versus 0.500000 for the constant reference. Logistic AP was 0.220533 versus 0.080729. These are reference development results, not final-test or independently reproduced student results. See `results/Baseline_Notes.md` and the score CSVs.

## Follow-up to interaction 2 - Local reproduction and interpretation

- Date: 2026-11-27.
- User providing execution evidence: Anaïs Berkowicz.
- Context: sequential execution of the supplied notebooks in VS Code; correction of a duplicated project-path selection before baseline loading.
- This is a continuation of interaction 2, not an additional critical model-design prompt. The supplied code remains AI-assisted.

### Actual user messages and outputs

The following are verbatim excerpts from the current conversation:

```text
j'ai reouvert le 02 baseline et relancer la premiere cellule et ca m'a donne ca Project: Home credit ml
```

```text
Development applications: 246,008; inputs: 120
```

```text
All five folds completed; the internal final test remains unopened.
```

### Local checks and observed results

- The exploration output confirmed 307,511 rows, 122 columns, unique application IDs, no missing labels and no fully duplicated rows. The dictionary has 219 entries.
- The saved split contains 246,008 development applications and 61,503 final-test applications. Baseline loading checked the input fingerprint and disjoint identifiers.
- Development checks found 67 inputs with missing values, 41 above 50%, 44,143 employment special codes, 2 unknown gender codes and no nonpositive incomes. The maximum income is 117,000,000 in unspecified currency units; no deletion was justified solely by this value.
- Fixed-cleaning assertions passed. Shared histogram boundaries were verified, and the regenerated age/income figures were supplied. This is local reproduction of AI-assisted correction A1, not independent student discovery.
- Five-fold development CV completed with no convergence failure. The displayed mean logistic ROC-AUC is 0.7455 (SD 0.0033), AP 0.2205 (SD 0.0055), precision 0.4586 and recall 0.0117 at threshold 0.5. The constant reference has ROC-AUC 0.5000 and AP 0.0807. Displayed summaries are rounded; generated CSVs retain the recorded numerical precision.
- The pooled OOF confusion matrix is TN=225875, FP=273, FN=19628, TP=232. A low recall at 0.5 does not contradict useful ranking scores. No operational threshold was selected or changed.
- Recorded environment: Windows 11, Python 3.13.7; numpy 2.3.5, pandas 2.2.3, scipy 1.17.0, scikit-learn 1.8.0, matplotlib 3.10.8, threadpoolctl 3.6.0, ipykernel 7.1.0. Seed 42; five folds; threshold 0.5.
- These are locally executed development results. The internal final test was not evaluated; no final model has been selected.

### Other project updates

Anaïs approved the revised milestone 1 PDF and provided submission deadlines of 20 November, 27 November, 4 December and 11 December 2026. Actual submission is not confirmed. Repository restructuring and Git exclusions were checked; the current files are staged but the new commit and push are not yet confirmed.

### Remaining work

Both members need to explain and defend their assigned modules, record actual independent contributions and continue the real prompt/audit history. Only one substantive AI flaw is currently documented. Further controlled experiments, the bounded AutoML search and later model comparisons remain to be completed. No additional audit cases or independent discoveries are invented. Clémence's shared participation and document/data review are recorded from Anaïs's explicit clarification below.

## Team-participation clarification before the commit

- Date: 2026-11-27.
- Author: Anaïs Berkowicz.
- Original user wording (excerpt):

```text
Ensuite par rapport a clemnce elle fait tout avec moi elle est a cote de moi et elle s'occupe aussi de bien comprendre les donnes et de verifier document les documents de son coté.
```

Anaïs reports that Clémence is present, works jointly throughout the session, helps understand the data and checks the documents on her side. CONTRIBUTIONS.md records these real shared activities. This clarification is a contribution update, not an additional critical scientific interaction and not evidence of an independent student discovery of the histogram flaw. No separate execution, original code authorship or completed individual oral assessment is claimed.
