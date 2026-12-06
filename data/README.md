# Input data

Only `sub_categories_dict.json` is distributed here. It maps each of the 18 food groups that are split into subcategories to its subcategories (112 in all).

Everything else in this folder is participant-level data from the Food & You (FAY) cohort, or is derived from it. Those files cannot be shared publicly because of participant privacy and ethical restrictions. You can request access from the corresponding author; access is subject to institutional ethical approval.

The raw 16S rRNA sequences are public: ENA project **PRJEB85942** and Qiita study **15880**.

All notebooks and scripts read from this folder using paths relative to their own location (for example `../../data/...`). `project_core` locates it from the repository root.

## Expected layout

```
data/
├── sub_categories_dict.json                  # distributed: food group -> subcategories
├── df_food_filtered.pkl                      # FAY food log, one row per logged item
├── HEI_and_dailyHEI_retest.csv               # HEI-2020 total scores per participant
├── HEI_scores_days_aggregated_retest.csv     # HEI-2020 component scores per participant
├── 20250728_menuCH_unique_foods_ingredients_1519_v74_final.csv  # menuCH fermented-food annotations (Figure 3e)
├── metadata_files/
│   ├── fay_meta_paper_version.csv            # participant metadata (covariates, diversity metrics)
│   ├── fay_meta_may24.csv                    # metadata used for the NOVA preparation
│   ├── meta_mixtures.csv                     # food additive intakes and additive mixture patterns
│   └── nova_group_annotations.csv            # NOVA groups for named (non-barcoded) foods
├── fay_meta_diets.csv                        # metadata used for the NOVA preparation
├── microbiome/                               # QIIME 2 (2024.2) outputs
│   ├── table_rarefied.tsv                    # rarefied ASV table
│   ├── taxonomy.tsv                          # ASV taxonomy
│   ├── prevalence_microbes.csv               # ASV prevalence across participants
│   ├── counts_data_with_taxonomy.csv         # ASV counts with taxonomy (XGBoost input)
│   └── unweighted_unifrac_distance_matrix.tsv
├── picrust2/                                 # PICRUSt2 outputs
│   ├── pathways_out/path_abun_unstrat_descrip.tsv
│   ├── KO_metagenome_out/pred_metagenome_unstrat_descrip.tsv
│   └── EC_metagenome_out/pred_metagenome_unstrat_descrip.tsv
└── openfoodfacts/
    └── df_food_openfoodfacts_merged.pkl      # Open Food Facts products matched to logged barcodes
```

The BIRDMAn jobs read their inputs from `analysis/birdman_analysis/slurm_outputs/data/table-filt.biom` and `metadata-filt.tsv`. Those files are also restricted and are not distributed.

## Files written by the pipeline

These are intermediate, participant-level files. The pipeline writes them here, and they must stay out of version control:

| File | Written by |
|---|---|
| `df_food_subs.csv`, `fg_item_counts_in_users_for_dmm.csv`, `fg_meal_counts_in_users_for_dmm.csv`, `metadata_files/meta_with_food_subgroups*.csv` | `processing/data_prep.ipynb` |
| `daywise_nova_food_summed.csv`, `merged_user_diet_nova.csv` | `processing/mfr_data_prep_NOVA.ipynb` |
| `metadata_files/meta_subfg_with_pattern.csv` | `analysis/ols_modeling/ols_gut_diversity.ipynb` |
| `metadata_files/meta_logratios.csv` | `analysis/birdman_analysis/birdman.ipynb` |
| `metadata_files/meta_dmm_diet_groups.csv` | `analysis/dmm_modeling/dmm_diets/dmm_diets_analysis.ipynb` |
