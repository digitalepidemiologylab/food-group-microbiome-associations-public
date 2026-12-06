#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category
sh "$BIRDMAN_SCRIPT" sauces_and_condiments_days_fraction

# Level 2 subcategories
sh "$BIRDMAN_SCRIPT" fat_emulsion_sauces_days_fraction
sh "$BIRDMAN_SCRIPT" fermented_umami_days_fraction
sh "$BIRDMAN_SCRIPT" vinegar_condiments_days_fraction
sh "$BIRDMAN_SCRIPT" pickled_condiments_days_fraction
sh "$BIRDMAN_SCRIPT" spicy_sauces_days_fraction
sh "$BIRDMAN_SCRIPT" tomato_based_days_fraction
sh "$BIRDMAN_SCRIPT" salad_dressings_days_fraction
sh "$BIRDMAN_SCRIPT" other_sauces_days_fraction
sh "$BIRDMAN_SCRIPT" dry_seasonings_days_fraction

