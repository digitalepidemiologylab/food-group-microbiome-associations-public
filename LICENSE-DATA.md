# Data and figure licensing

The **code** in this repository (`.py`, `.R`, `.sh` and `.ipynb` files) is released under the MIT License (see `LICENSE`).

All **other content** is released under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), with the exception listed below. This covers the food group and NOVA annotation tables, LLM prompts, result tables, supplementary data, and figures.

## Exception: Open Food Facts–derived data (ODbL 1.0)

Some files contain product information from [Open Food Facts](https://world.openfoodfacts.org), keyed by barcode: product names, generic names, categories, food groups and ingredient lists. Open Food Facts is made available under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/), and its individual contents under the [Database Contents License](https://opendatacommons.org/licenses/dbcl/1-0/). The following files are therefore made available under the ODbL 1.0, not CC BY 4.0:

- `processing/food_group_annotations/sub_categorisations/*/*_barcoded_foods.csv`
- `processing/nova_annotations/barcodes_missing_nova_from_openfoodfacts.csv`

Some files are derived in part from Open Food Facts product data. To the extent that they form a derivative database, they are also made available under the ODbL 1.0:

- `processing/food_group_annotations/outputs/barcoded_food_group_assignments.csv`
- `processing/food_group_annotations/sub_categorisations/*/categorisation_barcoded.csv`
- `processing/nova_annotations/nova_partial_results_missing_barcoded_foods.csv`

Attribution: product data © Open Food Facts contributors, https://world.openfoodfacts.org.

## Participant data

No participant-level data from the Food & You cohort are included in this repository. See `data/README.md` for how to request access.
