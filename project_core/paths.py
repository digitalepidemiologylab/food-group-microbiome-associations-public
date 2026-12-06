"""Locations of input data.

Input data are not distributed with this repository (see the README, "Data").
They are expected under ``data/`` at the repository root, which requires
installing this package in editable mode (``pip install -e .``).
"""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
MICROBIOME_DIR = DATA_DIR / "microbiome"
