#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: tea and coffee beverages
sh "$BIRDMAN_SCRIPT" tea_and_coffee_beverages_days_fraction

# Subcategories
sh "$BIRDMAN_SCRIPT" coffee_days_fraction
sh "$BIRDMAN_SCRIPT" rtd_tea_sugary_days_fraction
sh "$BIRDMAN_SCRIPT" brewed_tea_days_fraction
sh "$BIRDMAN_SCRIPT" mate_drinks_days_fraction
sh "$BIRDMAN_SCRIPT" kombucha_days_fraction
sh "$BIRDMAN_SCRIPT" other_related_beverages_days_fraction
sh "$BIRDMAN_SCRIPT" rtd_tea_non_sugary_days_fraction

