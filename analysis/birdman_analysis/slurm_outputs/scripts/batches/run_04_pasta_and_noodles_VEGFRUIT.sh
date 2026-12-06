#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: pasta and noodles
sh "$BIRDMAN_SCRIPT" pasta_and_noodles_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" prepared_pasta_dish_fg_eaten
sh "$BIRDMAN_SCRIPT" dumpling_pasta_fg_eaten
sh "$BIRDMAN_SCRIPT" noodles_instant_or_asian_fg_eaten
sh "$BIRDMAN_SCRIPT" plain_pasta_fg_eaten
sh "$BIRDMAN_SCRIPT" stuffed_pasta_fg_eaten
sh "$BIRDMAN_SCRIPT" wholegrain_or_altgrain_pasta_fg_eaten
sh "$BIRDMAN_SCRIPT" gluten_free_pasta_fg_eaten
sh "$BIRDMAN_SCRIPT" legume_high_protein_pasta_fg_eaten

