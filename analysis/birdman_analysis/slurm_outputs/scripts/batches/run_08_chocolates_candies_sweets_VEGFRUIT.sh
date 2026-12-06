#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: chocolates, candies, sweets
sh "$BIRDMAN_SCRIPT" chocolates_candies_sweets_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" filled_chocolate_praline_fg_eaten
sh "$BIRDMAN_SCRIPT" other_chocolate_fg_eaten
sh "$BIRDMAN_SCRIPT" candy_hard_or_lozenge_fg_eaten
sh "$BIRDMAN_SCRIPT" candy_gummy_fg_eaten
sh "$BIRDMAN_SCRIPT" dark_chocolate_fg_eaten
sh "$BIRDMAN_SCRIPT" chewing_gum_fg_eaten
sh "$BIRDMAN_SCRIPT" cocoa_powder_or_drink_fg_eaten

