# Final submission compliance review — 11 December 2026

Scope: review of the revised package against LAB5-FullProject.pdf (milestone table, pages 5–6), Project-Guidelines-ML-2026.pdf (pages 15–28) and Project Brief & Governance Policy. This review is not an award of marks or a new model evaluation.

| Requirement | Evidence in this package | Review result |
| --- | --- | --- |
| Final results, interpretation and critical analysis | Final report sections 5–11; fixed Windows run cd613bc7b996042b | Present |
| English scientific report; readable analytical synthesis | report/Rendu4_Berkowicz_Morin.pdf and matching LaTeX source, 11 pages | Present |
| Business question, dataset/source, EDA and preprocessing justification | Report sections 1–4, original development figures, notebook 01 | Present |
| Baseline and candidate comparisons, outside-course method and scientific reference | Report sections 4–5 and references; notebooks 02–05; CatBoost paper | Present |
| Validation boundary and overfitting discussion | Development/test split, training-fold transformations, fixed protocol, train/validation gaps | Present in recorded design and source evidence |
| Final model and threshold fixed before held-out evaluation | protocol.json, freeze_record.json and original completed-fit/evaluation records | Present; no choices revised in this documentation review |
| Uncertainty and limits | Final conditional bootstrap intervals and paired differences; report explains fixed-model/class-count scope | Present |
| Recall versus precision justification | Report section 8: illustrative sensitivity target, false alerts, no measured financial-cost optimum; positive means difficulty, not loan approval | Present |
| Class composition and accuracy explanation | Report sections 2 and 10: minority/total coefficient, majority/minority ratio, synthetic matrix-input 200% error | Present |
| Oral material | Actual presented PPTX, initial script and code-QA preparation | Present; no new rehearsal or oral grade inferred |
| Exact dependencies, seeds, relative project paths | requirements.txt, seed 42, notebook/source root resolution and original run environments | Present; full fresh training not repeated in this review |
| Code/notebook/results integrity | Six executed notebook-06 code cells, no recorded error; original source/run bytes retained | Present; private predictions/models not independently recomputed |
| Required governance files | CONTRIBUTIONS.md, PROMPT_LOG.md, AI_AUDIT.md under ai_governance/ | Present |
| Four technical AI error cases with evidence and corrections | A1 histogram bins, A5 cleaning reuse, A6 invalid metric inputs, A7 PR interpolation; A2 additionally covers provenance | Present; teacher decides substantive credit; fixes and effect on actual runs distinguished |
| Critical prompt log | Six principal entries P1–P6, with final-stage follow-ups, exact excerpts distinguished from summaries/adopted formulations | Present; early broad requests are not represented as fully constrained prompts |
| An entry per student in both logs | P5/A5 analytical entry attributed to Anaïs; P6/A6 analytical entry attributed to Clémence | Present with disclosed drafting/adoption; personal authorship and understanding cannot be certified by a file check |
| Module ownership and joint work | Four modules assigned across the pair; shared work and assistance disclosed in CONTRIBUTIONS.md | Present; LAB5 permits and encourages pairs, while the generic policy describes four students |
| Disclosure of substantial AI assistance | Prompt log, contribution record, audit and report section 10; ChatGPT tasks and reported Claude oral-formatting assistance | Present for the usage known in this conversation; no unseen prompts invented |
| ZIP folders and private-data exclusions | requirements.txt, notebooks/, src/, report/, ai_governance/; no raw applicant data, private probabilities, fitted models or virtual environment | Verified during packaging |
| Exact Moodle naming | Policy requests Group_XX_DS_Project.zip and report/Report_Group_XX.pdf | Pending actual group number or confirmation of a names-based substitute; current descriptive names are not claimed to satisfy that exact convention |
| GitHub publication and Moodle receipt | Files prepared locally against main 46f5e6c, checked 11 December | Pending publication; successful Moodle submission not inferred |

## Verification boundaries

The existing post-defence record reports 245 synthetic metric guardrail checks and 54 final source/aggregate consistency checks. It reproduces accuracy 2.0 on invalid matrix inputs and confirms rejection by the strict wrapper. These are software and aggregate checks, not new performance measurements. Numerical results, model choices, thresholds and notebooks remain unchanged. The actual presented PowerPoint is retained byte for byte.

No new normality test or p-value is invented: the report's bootstrap comparison does not require normally distributed input features. No precise financial cost ratio or operational lending optimum is inferred from this dataset.

## Remaining actions

1. The team reads and takes responsibility for the final report and individually attributed entries. The original formulations and true assistance remain disclosed.
2. If a group number is supplied, use the policy's exact ZIP name and place a copy of the final PDF at report/Report_Group_XX.pdf with the real number. Do not invent a number. If none exists, confirm the names-based convention in Moodle/the teacher's instructions.
3. Copy the project-relative update into the existing clone, review the staged diff, commit and push. Check the resulting remote commit and files.
4. Submit the complete archive to Moodle and retain the platform receipt. GitHub publication does not itself constitute Moodle submission.
