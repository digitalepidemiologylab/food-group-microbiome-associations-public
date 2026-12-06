#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: alcoholic beverages
sh "$BIRDMAN_SCRIPT" alcoholic_beverages_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" non_alcoholic_alternatives_fg_eaten
sh "$BIRDMAN_SCRIPT" spirits_rtd_seltzer_fg_eaten
sh "$BIRDMAN_SCRIPT" wine_others_fg_eaten
sh "$BIRDMAN_SCRIPT" beer_mixed_nonstandard_fg_eaten
sh "$BIRDMAN_SCRIPT" wine_white_fg_eaten
sh "$BIRDMAN_SCRIPT" wine_red_fg_eaten
sh "$BIRDMAN_SCRIPT" beer_lager_fg_eaten
sh "$BIRDMAN_SCRIPT" beer_ale_fg_eaten

