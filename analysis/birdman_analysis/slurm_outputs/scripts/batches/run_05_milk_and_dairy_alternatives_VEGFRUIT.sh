#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: milk and dairy alternatives
sh "$BIRDMAN_SCRIPT" milk_and_dairy_alternatives_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" milk_dessert_fg_eaten
sh "$BIRDMAN_SCRIPT" plain_milk_fg_eaten
sh "$BIRDMAN_SCRIPT" fermented_milk_fg_eaten
sh "$BIRDMAN_SCRIPT" plant_based_milk_alternatives_fg_eaten
sh "$BIRDMAN_SCRIPT" cream_and_culinary_dairy_fg_eaten
sh "$BIRDMAN_SCRIPT" flavored_milk_drink_fg_eaten
sh "$BIRDMAN_SCRIPT" protein_milk_or_supplement_fg_eaten

