#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs.sh"

# Broad category: vegetables
sh "$BIRDMAN_SCRIPT" vegetables_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" root_tuber_vegetables_days_fraction
sh "$BIRDMAN_SCRIPT" cruciferous_vegetables_days_fraction
sh "$BIRDMAN_SCRIPT" other_vegetables_days_fraction
sh "$BIRDMAN_SCRIPT" processed_vegetable_dishes_days_fraction
sh "$BIRDMAN_SCRIPT" mushrooms_and_fungi_days_fraction
sh "$BIRDMAN_SCRIPT" fruiting_vegetables_days_fraction
sh "$BIRDMAN_SCRIPT" leafy_vegetables_days_fraction
sh "$BIRDMAN_SCRIPT" fermented_pickled_vegetables_days_fraction
sh "$BIRDMAN_SCRIPT" allium_vegetables_days_fraction
sh "$BIRDMAN_SCRIPT" algae_seaweed_days_fraction
sh "$BIRDMAN_SCRIPT" herbs_days_fraction

