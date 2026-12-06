#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: sweet bakery
sh "$BIRDMAN_SCRIPT" sweet_bakery_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" biscuits_and_dry_baked_goods_days_fraction
sh "$BIRDMAN_SCRIPT" fried_and_ultra_processed_sweets_days_fraction
sh "$BIRDMAN_SCRIPT" cakes_and_batter_based_desserts_days_fraction
sh "$BIRDMAN_SCRIPT" yeast_leavened_pastries_days_fraction
sh "$BIRDMAN_SCRIPT" fruit_based_pastries_days_fraction
sh "$BIRDMAN_SCRIPT" cream_and_custard_desserts_days_fraction

