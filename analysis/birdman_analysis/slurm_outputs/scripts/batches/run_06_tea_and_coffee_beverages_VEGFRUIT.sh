#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: tea and coffee beverages
sh "$BIRDMAN_SCRIPT" tea_and_coffee_beverages_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" coffee_fg_eaten
sh "$BIRDMAN_SCRIPT" rtd_tea_sugary_fg_eaten
sh "$BIRDMAN_SCRIPT" brewed_tea_fg_eaten
sh "$BIRDMAN_SCRIPT" mate_drinks_fg_eaten
sh "$BIRDMAN_SCRIPT" kombucha_fg_eaten
sh "$BIRDMAN_SCRIPT" other_related_beverages_fg_eaten
sh "$BIRDMAN_SCRIPT" rtd_tea_non_sugary_fg_eaten

