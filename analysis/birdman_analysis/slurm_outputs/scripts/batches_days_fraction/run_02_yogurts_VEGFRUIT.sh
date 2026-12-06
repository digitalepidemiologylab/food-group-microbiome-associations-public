#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: yogurts
sh "$BIRDMAN_SCRIPT" yogurts_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" curd_days_fraction
sh "$BIRDMAN_SCRIPT" sweetened_yogurt_days_fraction
sh "$BIRDMAN_SCRIPT" probiotic_yogurt_days_fraction
sh "$BIRDMAN_SCRIPT" plain_yogurt_days_fraction
sh "$BIRDMAN_SCRIPT" other_yogurt_days_fraction
sh "$BIRDMAN_SCRIPT" plant_based_yogurt_days_fraction
sh "$BIRDMAN_SCRIPT" kefir_days_fraction
sh "$BIRDMAN_SCRIPT" sheep_goat_yogurt_days_fraction
sh "$BIRDMAN_SCRIPT" skyr_quark_days_fraction

