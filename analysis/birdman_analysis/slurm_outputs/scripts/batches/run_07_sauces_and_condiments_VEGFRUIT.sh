#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category
sh "$BIRDMAN_SCRIPT" sauces_and_condiments_fg_eaten

# Level 2 subcategories
sh "$BIRDMAN_SCRIPT" fat_emulsion_sauces_fg_eaten
sh "$BIRDMAN_SCRIPT" fermented_umami_fg_eaten
sh "$BIRDMAN_SCRIPT" vinegar_condiments_fg_eaten
sh "$BIRDMAN_SCRIPT" pickled_condiments_fg_eaten
sh "$BIRDMAN_SCRIPT" spicy_sauces_fg_eaten
sh "$BIRDMAN_SCRIPT" tomato_based_fg_eaten
sh "$BIRDMAN_SCRIPT" salad_dressings_fg_eaten
sh "$BIRDMAN_SCRIPT" other_sauces_fg_eaten
sh "$BIRDMAN_SCRIPT" dry_seasonings_fg_eaten

