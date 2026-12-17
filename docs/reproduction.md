# Reproduction guide

This guide maps the existing project to its actual checkout paths. It does not change the original dataset, model logic, reported metrics, or contributor credits.

## Files to open

| Purpose | Exact path from repository root |
|---|---|
| Original report | `0. Final_Report/SIADS696 MilestoneII Project Report_Team16.pdf` |
| Data preparation notebook | `1. Data_preparation/prepare_datasets.ipynb` |
| Frozen dataset path | `1. Data_preparation/df_final_frozen_62188.csv` |
| Shared supervised functions | `2. Supervised learning_modeling/supervised_pipeline.py` |
| First supervised experiment | `2. Supervised learning_modeling/SL_1_SMOTE_4Model(RF, XGBoost, LogiReg,KNN).ipynb` |
| Three-model ensemble experiment | `2. Supervised learning_modeling/SL_4_SMOTE_XGBoost(Hyper)_KNNRemoved_3Model_Ensemble_Acc_0.6922_F1_0.6677.ipynb` |
| KMeans analysis | `3. Unsupervised learning_modeling/UL_1_cluster_analysis_Kmeans_3d.ipynb` |
| DBSCAN failure analysis | `3. Unsupervised learning_modeling/UL_2_cluster_analysis_DBSCAN_Failure Case.ipynb` |

Spaces, punctuation, and the original spelling of filenames are significant. Quote complete paths in shell commands.

## Prepare data before running experiments

1. Preserve the original frozen dataset described in the README; do not regenerate upstream data just to reproduce the report.
2. The README states that this checkout includes samples or placeholders and links to the full Google Drive archive. Obtain the original full artifacts through that existing link if needed. Archive availability and access have not been verified by this documentation update.
3. Confirm the local CSV has the expected schema and the intended full snapshot. A matching filename alone does not establish that the file contains the complete dataset.
4. Keep embeddings, resampled data, labels and trained models from the same snapshot. Do not mix caches from different input rows or experiments.
5. Preserve downloaded artifacts separately from committed originals until their identity is established. Do not overwrite the repository's data or publish large models as part of setup.

## Environment and execution

The original README documents Python 3.9 and a pinned `requirements.txt`. Use an isolated environment when checking dependencies. This documentation update does **not** certify that all pinned versions install together; compatibility validation is a separate step.

Start by opening the chosen notebook from the table in a notebook editor. Inspect its file-loading and working-directory cells before executing: hosted paths or local paths may need to point to your copy of the original artifacts. Run a small data-loading check before launching training or generating embeddings.

`supervised_pipeline.py` defines reusable functions rather than a complete command-line training workflow. Running that file alone does not reproduce a model experiment. Its embedding and SMOTE helpers use relative cache filenames by default, resolved against the process working directory; pass explicit paths or deliberately set the working directory. The notebook determines the experiment's sequence.

The model directories present in the checkout are `saved_models_1/` through `saved_models_4/` inside `2. Supervised learning_modeling/`. Their presence does not prove that the files are complete trained models.

## Verification scope

On 2026-12-14, the paths above and the README directory listing were checked against the complete GitHub repository tree. The shared Python source was inspected for its function-only entry structure and relative cache defaults. No dependency installation, full dataset download, notebook execution, model retraining, or metric reproduction was performed. Any new numerical result must be recorded separately from the original report.

## Dependency and small-run findings — 2026-12-17

See [dependency check](dependency-check.md) for two failed installation-resolution
checks, a confirmed transformers/tokenizers pin conflict, and the exact commands.
The [small data-helper check](../tools/smoke_data_helpers.py) passed three synthetic
checks using the available numpy/pandas subset. It does not validate full pipeline
imports, the pinned environment, or the original model metrics. Full setup remains
blocked pending a separately validated compatible environment.
