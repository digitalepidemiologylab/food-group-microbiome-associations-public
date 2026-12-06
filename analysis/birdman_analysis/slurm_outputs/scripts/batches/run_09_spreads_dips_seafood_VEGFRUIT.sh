#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: spreads and dips
sh "$BIRDMAN_SCRIPT" spreads_and_dips_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" plant_based_savory_spreads_fg_eaten
sh "$BIRDMAN_SCRIPT" dairy_based_spreads_fg_eaten
sh "$BIRDMAN_SCRIPT" sweet_spreads_fg_eaten
sh "$BIRDMAN_SCRIPT" meat_and_fish_spreads_fg_eaten
sh "$BIRDMAN_SCRIPT" animal_fat_based_spreads_fg_eaten

# Broad category: seafood
sh "$BIRDMAN_SCRIPT" seafood_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" fish_fg_eaten
sh "$BIRDMAN_SCRIPT" non_fish_seafood_fg_eaten

