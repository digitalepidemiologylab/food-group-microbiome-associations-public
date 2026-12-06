# XGBoost classifiers

XGBoost models trained on gut microbiome composition (CLR-transformed ASV counts). In the paper they are used for **Figure 5b**: pairwise discrimination of the four DMM dietary profiles.

## Scripts

| Script | What it does | Writes to |
|---|---|---|
| `run_models_single.py` | Classifier for one target variable, repeated 100 times with random train/test splits. For `diet_group` it compares one pair of DMM diet groups and saves the per-iteration ROC curves. | `xgb_model_results/single_var/` |
| `run_models_diversity.py` | Classifies high vs low alpha diversity (Shannon, Faith's PD, observed features, Pielou) from dietary and anthropometric variables. | `xgb_model_results/diversity_pred/` |
| `run_models.py` | Classifier and regressor for every variable in `config/variables.py`, predicted from microbiome composition. | `xgb_model_results/` |

`utils/` holds the model and data helpers. `config/variables.py` defines the variable groups.

## Reproducing Figure 5b

Run from this folder. The inputs are `data/metadata_files/meta_dmm_diet_groups.csv`, written by `analysis/dmm_modeling/dmm_diets/dmm_diets_analysis.ipynb`, and `data/microbiome/counts_data_with_taxonomy.csv`.

```bash
for pair in "1 2" "1 3" "1 4" "2 3" "2 4" "3 4"; do
    python run_models_single.py diet_group $pair
done
```

This writes `xgb_model_results/single_var/roc_iters/roc__diet_group__levels<a>-<b>.pkl`. `dmm_diets_analysis.ipynb` reads these pickles to plot the median ROC curves. The AUROC and AUPRC values for each iteration are in `xgb_model_results/single_var/`.

All models use every available CPU core. Running on a server is recommended.

## Notebooks

- `xgb_analysis.ipynb`: summarizes classifier and regressor performance across variables.
- `xgb_diversity_prediction.ipynb`: summarizes the diversity classifiers and their feature importances.

## Included results

`xgb_model_results/` holds aggregate performance metrics, feature importances and ROC curves. It contains no participant-level data.
