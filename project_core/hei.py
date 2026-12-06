"""Corrected HEI-2020 scores (HEI retest).

The HEI-2020 scores were recomputed. The old HEI, daily_HEI and quartile columns
were removed from the metadata files (originals kept in
data/metadata_files/version_before_retest/), so notebooks add the corrected
scores with ``add_hei_scores``.
"""

import os
import warnings

import pandas as pd

HEI_SCORES_FILE = "HEI_and_dailyHEI_retest.csv"
HEI_COMPONENTS_FILE = "HEI_scores_days_aggregated_retest.csv"

HEI_SCORE_COLUMNS = ["HEI", "daily_HEI", "HEI_Quartile", "daily_HEI_Quartile"]
HEI_COMPONENTS = [
    "total_fruits",
    "whole_fruits",
    "total_vegetables",
    "greens_and_beans",
    "whole_grains",
    "dairy",
    "protein_foods",
    "seafood_plant_proteins",
    "fatty_acids",
    "refined_grains",
    "sodium",
    "added_sugars",
    "saturated_fats",
]
QUARTILES = ["Q1", "Q2", "Q3", "Q4"]


def load_hei_scores(data_dir, components=False, key="subject_key"):
    """Corrected HEI scores indexed by subject_key.

    Returns HEI, daily_HEI and their quartiles; with ``components=True`` also
    the 13 HEI-2020 component scores (which sum to HEI).
    """
    scores = pd.read_csv(os.path.join(data_dir, HEI_SCORES_FILE)).set_index(key)
    scores = scores[HEI_SCORE_COLUMNS]
    if not components:
        return scores

    comp = pd.read_csv(os.path.join(data_dir, HEI_COMPONENTS_FILE)).set_index(key)
    common = scores.index.intersection(comp.index)
    diff = (comp.loc[common, "total_score"] - scores.loc[common, "HEI"]).abs().max()
    if diff > 1e-9:
        raise ValueError(f"HEI in {HEI_SCORES_FILE} does not match the component total")
    return scores.join(comp[HEI_COMPONENTS], how="left")


def add_hei_scores(df, data_dir, components=False, key="subject_key"):
    """Return a copy of ``df`` with the corrected HEI-2020 scores added.

    Scores come from ``data_dir/HEI_and_dailyHEI_retest.csv`` and are matched on
    ``key`` (a column, or the index when it is not a column). Quartiles are
    ordered categoricals (Q1 < Q4). Existing columns with the same names are
    replaced. With ``components=True`` the 13 component scores are added too.
    """
    hei = load_hei_scores(data_dir, components=components, key=key)
    out = df.drop(columns=[c for c in hei.columns if c in df.columns])
    keys = out[key] if key in out.columns else out.index.to_series(index=out.index)
    for c in hei.columns:
        out[c] = keys.map(hei[c]).to_numpy()
    for c in ("HEI_Quartile", "daily_HEI_Quartile"):
        out[c] = pd.Categorical(out[c], categories=QUARTILES, ordered=True)

    n_missing = int(out["HEI"].isna().sum())
    if n_missing:
        warnings.warn(f"{n_missing} of {len(out)} rows have no corrected HEI score")
    return out
