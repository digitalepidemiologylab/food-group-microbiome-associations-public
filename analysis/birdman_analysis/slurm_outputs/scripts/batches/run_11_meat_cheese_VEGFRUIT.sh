#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

# Broad category: meat
sh "$BIRDMAN_SCRIPT" meat_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" fresh_red_meat_fg_eaten
sh "$BIRDMAN_SCRIPT" mixed_dishes_and_sandwiches_fg_eaten
sh "$BIRDMAN_SCRIPT" fresh_white_meat_fg_eaten
sh "$BIRDMAN_SCRIPT" processed_meat_fg_eaten

# Broad category: cheese
sh "$BIRDMAN_SCRIPT" cheese_fg_eaten

# Subcategories
sh "$BIRDMAN_SCRIPT" mixed_dish_cheese_containing_fg_eaten
sh "$BIRDMAN_SCRIPT" fresh_cheese_fg_eaten
sh "$BIRDMAN_SCRIPT" mold_ripened_cheese_fg_eaten
sh "$BIRDMAN_SCRIPT" aged_cheese_fg_eaten
sh "$BIRDMAN_SCRIPT" processed_cheese_fg_eaten
sh "$BIRDMAN_SCRIPT" brined_cheese_fg_eaten

