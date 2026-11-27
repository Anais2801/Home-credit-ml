# AI assistance prompt log

## Status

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

### Human checks and decision status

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
