#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: alcoholic beverages
sh "$BIRDMAN_SCRIPT" alcoholic_beverages_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" non_alcoholic_alternatives_days_fraction
sh "$BIRDMAN_SCRIPT" spirits_rtd_seltzer_days_fraction
sh "$BIRDMAN_SCRIPT" wine_others_days_fraction
sh "$BIRDMAN_SCRIPT" beer_mixed_nonstandard_days_fraction
sh "$BIRDMAN_SCRIPT" wine_white_days_fraction
sh "$BIRDMAN_SCRIPT" wine_red_days_fraction
sh "$BIRDMAN_SCRIPT" beer_lager_days_fraction
sh "$BIRDMAN_SCRIPT" beer_ale_days_fraction

