#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs.sh"

# Broad category: fruits
sh "$BIRDMAN_SCRIPT" fruits_fg_eaten
sh "$BIRDMAN_SCRIPT" juices_syrups_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" canned_or_cooked_fruit_fg_eaten
sh "$BIRDMAN_SCRIPT" dried_fruit_fg_eaten
sh "$BIRDMAN_SCRIPT" fresh_whole_fruit_fg_eaten
sh "$BIRDMAN_SCRIPT" fruit_puree_juice_smoothie_fg_eaten
sh "$BIRDMAN_SCRIPT" olives_and_avocado_fg_eaten
sh "$BIRDMAN_SCRIPT" processed_fruit_products_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" diluted_or_nectar_juice_fg_eaten
sh "$BIRDMAN_SCRIPT" syrup_or_concentrate_fg_eaten
sh "$BIRDMAN_SCRIPT" other_non_juice_drink_fg_eaten
sh "$BIRDMAN_SCRIPT" pure_juice_fg_eaten
sh "$BIRDMAN_SCRIPT" smoothie_or_puree_fg_eaten
sh "$BIRDMAN_SCRIPT" shots_functional_fg_eaten
