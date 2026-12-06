#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: bread
sh "$BIRDMAN_SCRIPT" bread_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" white_refined_breads_days_fraction
sh "$BIRDMAN_SCRIPT" wholegrain_multigrain_breads_days_fraction
sh "$BIRDMAN_SCRIPT" enriched_sweet_breads_days_fraction
sh "$BIRDMAN_SCRIPT" sourdough_fermented_breads_days_fraction

# Broad category: breakfast cereals
sh "$BIRDMAN_SCRIPT" breakfast_cereals_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" whole_grain_minimally_processed_days_fraction
sh "$BIRDMAN_SCRIPT" refined_sweetened_cereals_days_fraction
sh "$BIRDMAN_SCRIPT" muesli_granola_days_fraction
sh "$BIRDMAN_SCRIPT" cereal_bars_snacks_days_fraction

# Broad category: rice and grains
sh "$BIRDMAN_SCRIPT" rice_and_grains_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" processed_grain_days_fraction
sh "$BIRDMAN_SCRIPT" whole_grain_days_fraction
sh "$BIRDMAN_SCRIPT" refined_grain_days_fraction

