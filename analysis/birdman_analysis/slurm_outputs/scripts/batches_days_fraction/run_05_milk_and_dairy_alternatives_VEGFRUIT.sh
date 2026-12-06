#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: milk and dairy alternatives
sh "$BIRDMAN_SCRIPT" milk_and_dairy_alternatives_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" milk_dessert_days_fraction
sh "$BIRDMAN_SCRIPT" plain_milk_days_fraction
sh "$BIRDMAN_SCRIPT" fermented_milk_days_fraction
sh "$BIRDMAN_SCRIPT" plant_based_milk_alternatives_days_fraction
sh "$BIRDMAN_SCRIPT" cream_and_culinary_dairy_days_fraction
sh "$BIRDMAN_SCRIPT" flavored_milk_drink_days_fraction
sh "$BIRDMAN_SCRIPT" protein_milk_or_supplement_days_fraction

