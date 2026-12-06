# Supplementary data: Figure 2 (food intake and Shannon diversity)

Where each file comes from:
- **Figure 2a table:** written by the cell after "Merged Results" in `analysis/ols_modeling/ols_gut_diversity.ipynb`.
- **Elastic net and Figure 2b tables:** written by the "Supplementary tables" cell at the end of the same notebook.
- **Mediation table (Figure 2c):** written by `analysis/ols_modeling/mediation_analysis.ipynb`.

All of them are packaged into one workbook in this folder, `Supplementary_Data_Figure2.xlsx`, with a README sheet and readable headers. The workbook is built by `build_supplementary_data.py`, also in this folder. Rebuild it after rerunning the notebooks; it needs `openpyxl`:

```
python analysis/ols_modeling/supplementary/build_supplementary_data.py
```

## Analysis set
- **Participants:** n = 925 with complete covariate and dietary data.
- **Outcome:** Shannon entropy.
- **Covariates:** age, BMI, energy intake (kcal), defecation frequency, total additive intake, gender, language region, urbanity, smoking, antibiotic treatment and batch.
- **Candidate foods:** 124 food (sub)groups, with water excluded. Each was modelled either as intake amount (`*_fg_eaten`, mean g/day) or as consumption frequency (`*_days_fraction`, fraction of recorded days).

## Methods
- **Cross-validation:** the outer loop is 10-fold CV repeated 10 times (100 test folds of about 92 participants).
- **Within each training fold:**
  - continuous covariates were standardized
  - the outcome and the foods were residualized on the covariates by OLS, so the covariates are unpenalized
  - the residualized foods were standardized
  - the elastic net settings were chosen by an inner 10-fold CV (l1_ratio in {0.1, 0.5, 0.9, 1.0}, 100 alphas), with the residualization and scaling re-fitted on every inner training split.
- **Predictions** are on the original Shannon scale.
- **Final selection:** the same procedure was applied to all 925 participants. These are the coefficients reported below and the foods used for Figure 2b.

## Files

| File | Content |
|---|---|
| `Supplementary_Data_Figure2.xlsx` | All tables below in one workbook, one sheet each, plus a README sheet. |
| `build_supplementary_data.py` | Builds the workbook from the CSV tables in this folder. |
| `figure2a_single_food_ols.csv` | Single-food OLS models (Figure 2a) for every food: 143 foods × 2 exposure types (intake amount, consumption frequency), including the broad groups and water. Gives β per SD of the exposure, HC3 SE, 95% CI, p, and the Benjamini–Hochberg q within each exposure type. `shown_in_figure_2a` is true when the CI excludes zero and the food is not a broad group split into subgroups (21 amount and 25 frequency variables). |
| `enet_nested_cv_performance.csv` | One row per model (covariates only; + intake amounts; + consumption frequencies). Out-of-sample R² and RMSE per test fold (mean, SD, min, max) and pooled within each repeat (mean, SD over 10 repeats). Also the number of foods selected per training fold (median, Q1, Q3) and the final alpha, l1_ratio and number of selected foods. |
| `enet_nested_cv_model_comparisons.csv` | Paired comparisons on identical folds: each diet model vs covariates only, and amounts vs frequencies. Includes the change in R² (per fold and pooled), the change in RMSE, the % of folds where the first model is better, and the Nadeau–Bengio corrected resampled t-test (t, p). |
| `enet_nested_cv_fold_metrics.csv` | Supplementary data: R², RMSE, chosen alpha and l1_ratio, and the number of selected foods for every outer fold (10 repeats × 10 folds × 3 models). |
| `enet_food_coefficients.csv` | All 124 candidate foods, for both the intake-amount and the consumption-frequency elastic net. Includes the final coefficient (per SD of the covariate-residualized food), whether the food was selected, the % of the 100 outer training folds in which it was selected, and its mean coefficient across those folds. |
| `enet_selected_foods_ols_refit.csv` | OLS refit of covariates plus the selected foods, for each diet model, with HC3 robust SEs, 95% CIs and p-values. Coefficients are per unit of the raw variable (g/day or fraction of days). These are descriptive only, because inference after penalized selection is not formally valid. These coefficients define the predicted-diversity score used for the dietary profiles. |
| `mediation_hei_full_vs_leave_out.csv` | Written by `mediation_analysis.ipynb`: mediation through HEI-2020 for every Figure 2a food and dietary fiber, using the corrected HEI scores. It gives the total effect, plus the direct and indirect effects (indirect with 95% bootstrap CI, % mediated and bootstrap p) for two mediators: the full HEI, and HEI without the food-group component(s) that score the food. The second is the Figure 2c version. Effects are in SD units. |
| `figure2b_top_decile_dietary_profile.csv` | Source data for Figure 2b, one row per selected intake-amount food. Gives the mean intake (g/day) in the top and bottom deciles of predicted Shannon diversity (Monte Carlo diets: 50,000 draws, resampled with replacement from the 692 of 925 participants whose intake lies within the 1st–99th percentile for all 28 selected foods), the median portion size (g), the estimated weekly portions in the top decile (7 × top-decile mean ÷ median portion), the direction, and whether the food is shown in Figure 2b (estimated weekly portions ≥ 0.1). Also the OLS refit and elastic net coefficients and the outer-fold selection %. |
