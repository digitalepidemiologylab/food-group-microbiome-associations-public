# Food group and gut microbiome associations in the Food & You cohort

This repository holds the analysis code for:

> Singh R, Burton-Pimentel KJ, Salathé M. **Food-specific associations with the gut microbiome depend on consumption frequency and amount.** *(in submission)*

The study links habitual intake of 32 food groups, 18 of them split into 112 subcategories, with a focus on fermented foods, to gut microbiome diversity, composition and predicted function. Dietary data are app-based food records from the Food & You (FAY) digital cohort in Switzerland, paired with 16S rRNA gut microbiome profiles (n = 925 in the main models).

## Where each figure comes from

Paths are relative to `analysis/`. Figures are written to `analysis/figures/`.

| Figure | Panel | Code | Output |
|---|---|---|---|
| **1** | a | `descriptive_analysis/foodgroup_descriptive.ipynb` | `days_fraction_boxplot_subcategories.png` |
| | b | `descriptive_analysis/foodgroup_descriptive.ipynb` | `foodgroup_corr_nova.png` |
| | c | `descriptive_analysis/foodgroup_descriptive.ipynb` | `corr_clustermap_bg_amount_vars.png` |
| | d | `descriptive_analysis/intake_extremes_analysis.ipynb` | `broad_fg_intake_all_data_analysis_with_ordering.png` |
| **2** | a | `ols_modeling/ols_gut_diversity.ipynb` | `forest_plot_foodvars_all.png` |
| | b | `ols_modeling/ols_gut_diversity.ipynb` (elastic net + Monte Carlo diets); sensitivity in `ols_modeling/mc_trimming_sensitivity.ipynb` | `weekly_intake_and_freq.png` |
| | c | `ols_modeling/mediation_analysis.ipynb` | `mediation_direct_indirect_comparison.png` |
| **3** | a | `birdman_analysis/birdman.ipynb` | `lr_correlation_clustermap_all_subcategories.png` |
| | b | `birdman_analysis/common_significant_taxa_comparison.ipynb` | `common_significant_taxa_comparison_subcategories.png` |
| | c | `birdman_analysis/birdman.ipynb` | `diff_abun_counts.png` |
| | d | `birdman_analysis/common_significant_taxa_comparison_network.ipynb` | `network_common_significant_taxa_cheese_yogurt_curd.png` |
| | e | `microbes_in_foods/menuch_food_bacteria.ipynb` ¹ | `environmental_food_microbe_network.png` |
| **4** | a | `picrust_associations/maaslin_foodgroups.R` → `maaslin_analysis.ipynb` | `volcano_plot_selected_sigfeats.png` |
| | b | `picrust_associations/pathway_mediation_analysis.ipynb` | `shannon_corr_counts_by_superclass.png` |
| | c | `picrust_associations/maaslin_analysis.ipynb` | `posneg_counts_pathway_superclass.png` |
| | d | `picrust_associations/maaslin_analysis.ipynb` | `clustermap_sigfeats_by_vars_plain_yogurt_curd_fresh_cheese.png` |
| **5** | a | `dmm_modeling/dmm_diets/dmm_foodcounts.R` → `dmm_diets_analysis.ipynb` | `dmm_diet_profiles.png` |
| | b | `xgb_ml_analysis/run_models_single.py` → `dmm_modeling/dmm_diets/dmm_diets_analysis.ipynb` | `dmm_diet_roc.png` |
| | c | `dmm_modeling/dmm_diets/pcoa_dmm.R` | `pcoa_dmm_diet_groups.png` |
| | d | `dmm_modeling/dmm_diets/dmm_diets_analysis.ipynb` | `dmm_diet_group_characteristics.png` |
| **Suppl. 1** | a | `descriptive_analysis/foodgroup_descriptive.ipynb` | `prevalence_barh_foodgroups*.png` |
| | b | `descriptive_analysis/foodgroup_descriptive.ipynb` | `amount_permeal_vs_perday_boxplot*.png` |
| **Suppl. 2** | a | `descriptive_analysis/foodgroup_descriptive.ipynb` | `foodgroup_corr_gut_diversities.png` |
| | b | `ols_modeling/compare_betas.ipynb` | `freq_vs_amount_effectsize_barplot.png` |
| **Suppl. 3** | | `birdman_analysis/common_significant_taxa_comparison_network.ipynb` | `network_common_significant_taxa_wine_beer_vinegar.png` |
| **Suppl. Data 1** | | `ols_modeling/supplementary/` (see its README) | `Supplementary_Data_Figure2.xlsx` |

¹ Figure 3e also needs the menuCH food matches (`processing/match_menuch_fermented_foods/outputs/`) and the menuCH fermented-food annotations from Pertziger et al. Neither is distributed here.

## Repository layout

```
├── processing/                     # Raw food records → per-participant food group intakes
│   ├── data_prep.ipynb             # Main preparation: food groups, subcategories, additives, NOVA
│   ├── mfr_data_prep_NOVA.ipynb    # NOVA processing-level preparation
│   ├── food_group_annotations/     # LLM-assisted food group annotation (scripts, prompts, outputs)
│   └── nova_annotations/           # NOVA groups for foods missing them in Open Food Facts
├── analysis/
│   ├── descriptive_analysis/       # Figure 1, Supplementary Figures 1–2a
│   ├── ols_modeling/               # Figure 2, Supplementary Figure 2b, Supplementary Data 1
│   ├── birdman_analysis/           # Figure 3a–d, Supplementary Figure 3 (BIRDMAn differential abundance)
│   ├── microbes_in_foods/          # Figure 3e
│   ├── picrust_associations/       # Figure 4 (PICRUSt2 + MaAsLin3)
│   ├── dmm_modeling/               # Figure 5 (Dirichlet multinomial mixture dietary profiles)
│   ├── xgb_ml_analysis/            # Figure 5b classifiers (XGBoost)
│   ├── gam_partial_dependence/     # Exploratory; not in the paper
│   └── figures/                    # Figure panels
├── project_core/                   # Shared Python helpers (constants, regression, HEI, microbiome)
├── data/                           # Input data (restricted, not distributed; see data/README.md)
├── environment.yml                 # Python environment
└── install_r_packages.R            # R packages
```

## Setup

```bash
conda env create -f environment.yml
conda activate fay-food-groups
pip install -e .                 # project_core, in editable mode so it can find data/
Rscript install_r_packages.R     # DirichletMultinomial, maaslin3, vegan, ...
```

The paper used Python 3.13.5 and R 4.5.2. BIRDMAn ran on a SLURM cluster through `birdman-cli` (see `analysis/birdman_analysis/slurm_outputs/scripts/`).

## Data

Participant-level dietary, demographic and clinical data **cannot be shared publicly** because of participant privacy and ethical restrictions. You can request access from the corresponding author; access is subject to institutional ethical approval. The raw 16S rRNA sequences are public: ENA project **PRJEB85942** and Qiita study **15880**.

`data/README.md` lists every input file the code expects and where each one goes.

**This repository does include** (no participant-level data):

- The food group, subcategory and NOVA annotation tables and the prompts used to produce them (`processing/`).
- Aggregate results:
  - single-food OLS, elastic net and mediation tables (`analysis/ols_modeling/results/`, `analysis/ols_modeling/supplementary/`)
  - BIRDMAn per-taxon results (`analysis/birdman_analysis/slurm_outputs/outputs_adjusted_covs/*/results/differential_taxa.tsv`)
  - fitted DMM parameters and diet-group summaries (`analysis/dmm_modeling/dmm_diets/dmm_itemcounts/`)
  - XGBoost ROC curves (`analysis/xgb_ml_analysis/xgb_model_results/`)
- The figure panels (`analysis/figures/`).

**Not included:**

- All participant-level inputs and intermediates, including per-participant DMM assignments.
- The BIRDMAn posterior summaries (`beta_var.tsv`). `birdman.ipynb` needs them to compute log ratios (Figure 3a, 3c).
- The MaAsLin3 output folder (re-create it with `maaslin_foodgroups.R`).
- The menuCH matching inputs for Figure 3e.

All notebook outputs have been cleared.

## Running the pipeline

Run each notebook or script from its own folder. Paths are relative to the file's location.

1. **Food annotation** (optional; outputs included). The scripts in `processing/food_group_annotations/` assign food groups with an OpenAI model: five runs per item, then a majority vote. They need `OPENAI_API_KEY` in a `.env` file. Subcategories were assigned with the prompts in `sub_categorisations/*/prompt.txt`. NOVA groups for barcoded foods missing from Open Food Facts come from `nova_annotations/annotations_for_missing_barcoded_foods.ipynb`.
2. **Preparation.** Run `processing/mfr_data_prep_NOVA.ipynb`, then `processing/data_prep.ipynb`. These write the per-participant intake tables to `data/`.
3. **Descriptive analyses and diversity models:**
   - `descriptive_analysis/*.ipynb`
   - `ols_modeling/ols_gut_diversity.ipynb`, which writes `meta_subfg_with_pattern.csv`
   - `ols_modeling/compare_betas.ipynb` and `ols_modeling/mc_trimming_sensitivity.ipynb`
4. **Differential abundance:**
   - Submit the BIRDMAn jobs with `birdman_analysis/slurm_outputs/scripts/batches*/run_*.sh`. Set `BIRDMAN_EMAIL` for SLURM notifications.
   - Then run `birdman_analysis/birdman.ipynb`, which writes `meta_logratios.csv`.
   - Then run the two `common_significant_taxa_comparison*.ipynb` notebooks.
5. **Mediation.** Run `ols_modeling/mediation_analysis.ipynb`, then rebuild the workbook with `python analysis/ols_modeling/supplementary/build_supplementary_data.py`.
6. **Predicted function.** Run `Rscript maaslin_foodgroups.R`, then `maaslin_analysis.ipynb` and `pathway_mediation_analysis.ipynb` (all in `picrust_associations/`).
7. **Dietary profiles:**
   - `Rscript dmm_foodcounts.R`
   - `dmm_diets_analysis.ipynb`, which writes `meta_dmm_diet_groups.csv`
   - the XGBoost ROC runs (see `analysis/xgb_ml_analysis/README.md`)
   - `Rscript pcoa_dmm.R`

   The ROC curves are included, so `dmm_diets_analysis.ipynb` produces Figure 5b without re-running XGBoost.

To keep participant data out of git, install the notebook-stripping hook before committing: `pip install pre-commit && pre-commit install`.

## License

Code is released under the [MIT License](LICENSE). Annotation tables, results and figures are released under CC BY 4.0, except the files derived from Open Food Facts, which are under ODbL 1.0. See [LICENSE-DATA.md](LICENSE-DATA.md).

## Citation

If you use this code, please cite the article above. Citation metadata is in [CITATION.cff](CITATION.cff).
