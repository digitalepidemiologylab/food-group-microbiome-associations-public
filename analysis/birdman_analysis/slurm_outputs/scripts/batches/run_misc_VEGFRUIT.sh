#!/bin/bash
set -euo pipefail

BIRDMAN_SCRIPT="../submit_jobs_adjusted_covs_vegfruits.sh"

sh "$BIRDMAN_SCRIPT" Pattern1
sh "$BIRDMAN_SCRIPT" nova_1_fg_eaten
sh "$BIRDMAN_SCRIPT" nova_2_fg_eaten
sh "$BIRDMAN_SCRIPT" nova_3_fg_eaten
sh "$BIRDMAN_SCRIPT" nova_4_fg_eaten
