#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: spreads and dips
sh "$BIRDMAN_SCRIPT" spreads_and_dips_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" plant_based_savory_spreads_days_fraction
sh "$BIRDMAN_SCRIPT" dairy_based_spreads_days_fraction
sh "$BIRDMAN_SCRIPT" sweet_spreads_days_fraction
sh "$BIRDMAN_SCRIPT" meat_and_fish_spreads_days_fraction
sh "$BIRDMAN_SCRIPT" animal_fat_based_spreads_days_fraction

# Broad category: seafood
sh "$BIRDMAN_SCRIPT" seafood_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" fish_days_fraction
sh "$BIRDMAN_SCRIPT" non_fish_seafood_days_fraction

