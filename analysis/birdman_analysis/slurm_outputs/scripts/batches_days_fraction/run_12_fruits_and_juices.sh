#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs.sh"

# Broad category: fruits
sh "$BIRDMAN_SCRIPT" fruits_days_fraction
sh "$BIRDMAN_SCRIPT" juices_syrups_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" canned_or_cooked_fruit_days_fraction
sh "$BIRDMAN_SCRIPT" dried_fruit_days_fraction
sh "$BIRDMAN_SCRIPT" fresh_whole_fruit_days_fraction
sh "$BIRDMAN_SCRIPT" fruit_puree_juice_smoothie_days_fraction
sh "$BIRDMAN_SCRIPT" olives_and_avocado_days_fraction
sh "$BIRDMAN_SCRIPT" processed_fruit_products_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" diluted_or_nectar_juice_days_fraction
sh "$BIRDMAN_SCRIPT" syrup_or_concentrate_days_fraction
sh "$BIRDMAN_SCRIPT" other_non_juice_drink_days_fraction
sh "$BIRDMAN_SCRIPT" pure_juice_days_fraction
sh "$BIRDMAN_SCRIPT" smoothie_or_puree_days_fraction
sh "$BIRDMAN_SCRIPT" shots_functional_days_fraction
