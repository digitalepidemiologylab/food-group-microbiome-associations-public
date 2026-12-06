#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: bread
sh "$BIRDMAN_SCRIPT" bread_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" white_refined_breads_fg_eaten
sh "$BIRDMAN_SCRIPT" wholegrain_multigrain_breads_fg_eaten
sh "$BIRDMAN_SCRIPT" enriched_sweet_breads_fg_eaten
sh "$BIRDMAN_SCRIPT" sourdough_fermented_breads_fg_eaten

# Broad category: breakfast cereals
sh "$BIRDMAN_SCRIPT" breakfast_cereals_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" whole_grain_minimally_processed_fg_eaten
sh "$BIRDMAN_SCRIPT" refined_sweetened_cereals_fg_eaten
sh "$BIRDMAN_SCRIPT" muesli_granola_fg_eaten
sh "$BIRDMAN_SCRIPT" cereal_bars_snacks_fg_eaten

# Broad category: rice and grains
sh "$BIRDMAN_SCRIPT" rice_and_grains_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" processed_grain_fg_eaten
sh "$BIRDMAN_SCRIPT" whole_grain_fg_eaten
sh "$BIRDMAN_SCRIPT" refined_grain_fg_eaten

