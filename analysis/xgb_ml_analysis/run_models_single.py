"""Main script to run the ML analysis."""

import pandas as pd
from utils.data_processing import combine_feature_importances
from utils.model_utils import (
    model_feature_classifier_performance,
    model_feature_regressor_performance,
)
import pickle
import sys
import os

from project_core.constants import FOOD_CATEGORIES


def create_quartiles(df, column_name, ncut=4):
    """Add quartile categories (1-4) for a specified column in a DataFrame."""
    df_copy = df.copy()
    df_copy[column_name + "_quartile"] = pd.qcut(
        df_copy[column_name], q=ncut, labels=[f"Q{i}" for i in range(1, ncut + 1)]
    )
    return df_copy


def sanitize_for_filename(s: str) -> str:
    return "".join(c if c.isalnum() or c in ["_", "-"] else "_" for c in str(s))


def resolve_variable_name(raw_var: str) -> str:
    """Map a user-provided variable name to the actual column used in meta."""
    if raw_var in FOOD_CATEGORIES:
        return f"{raw_var}_fg_eaten"
    return raw_var


def parse_cli_var(argv) -> str:
    if len(argv) < 2:
        raise SystemExit(
            "Usage: python run_models_single.py <variable_name> [<level_a> <level_b>]\n"
            "Example: python run_models_single.py fruits\n"
            "Example: python run_models_single.py diet_group 1 2"
        )
    return argv[1]


def parse_cli_levels(argv):
    """Optional pair of DMM diet groups to compare, e.g. `diet_group 1 2`."""
    if len(argv) >= 4:
        return [int(argv[2]), int(argv[3])]
    return LEVELS


def save_roc_iters(out_path, fpr_iters, tpr_iters, roc_auc_iters, meta=None):
    payload = {
        "fpr_iters": fpr_iters,
        "tpr_iters": tpr_iters,
        "roc_auc_iters": roc_auc_iters,
        "meta": meta or {},
    }
    with open(out_path, "wb") as f:
        pickle.dump(payload, f)


# Analysis parameters
TOP_N_FEATS = 40
NUM_ITER_CLR = 100  # Modify this to reduce the number of iterations for classification!
NUM_ITER_REG = 100  # Modify this to reduce the number of iterations for regression!

LEVELS = [3, 4]  # default diet-group pair; override on the command line


def main():
    """Run the main analysis pipeline."""
    raw_var = parse_cli_var(sys.argv)
    diet_levels = parse_cli_levels(sys.argv)
    var_to_analyze = resolve_variable_name(raw_var)
    run_tag = sanitize_for_filename(var_to_analyze)

    os.makedirs("./xgb_model_results/single_var", exist_ok=True)
    failed_quartiles_file = (
        f"./xgb_model_results/single_var/failed_quartile_vars__{run_tag}.txt"
    )

    # Load data
    meta = pd.read_csv("../../data/metadata_files/meta_dmm_diet_groups.csv")

    counts_data = pd.read_csv(
        "../../data/microbiome/counts_data_with_taxonomy.csv",
        index_col=0,
    )

    # Preprocess urbanity
    if "urbanity" in meta.columns:
        meta["urbanity"] = meta["urbanity"].map(
            lambda i: "urban" if i == "urban" else "non-urban"
        )

    # Initialize results containers
    performance_reg_all_mb = {}
    performance_auroc_all_mb = {}
    performance_auprc_all_mb = {}
    performance_precision_all_mb = {}
    performance_recall_all_mb = {}
    featImp_top_all_mb = pd.DataFrame()

    # Run analysis for the requested variable
    col = var_to_analyze
    print(f"\nProcessing variable: {col}")

    if col not in [
        "age_group_2",
        "language",
        "urbanity",
        "swiss_citizen",
        "diet_group",
    ]:
        try:
            meta = create_quartiles(meta, col, ncut=4)
        except ValueError:
            print(f"Error creating quartiles for {col}")
            with open(failed_quartiles_file, "a") as f:
                f.write(f"{col}\n")
            return

    # Set up classification parameters
    if col == "age_group_2":
        levels = ["<35", ">50"]
        make_quartiles = False
    elif col == "language":
        levels = ["latin", "german"]
        make_quartiles = False
    elif col == "urbanity":
        levels = ["urban", "non-urban"]
        make_quartiles = False
    elif col == "swiss_citizen":
        levels = ["swiss", "foreign"]
        make_quartiles = False
    elif col == "diet_group":
        levels = diet_levels
        make_quartiles = False
    else:
        levels = ["Q1", "Q4"]
        make_quartiles = True

    # Run classifier
    (
        auroc_iters,
        auprc_iters,
        featImp_iters,
        fpr_iters,
        tpr_iters,
        precision_iters,
        recall_iters,
    ) = model_feature_classifier_performance(
        meta,
        counts_data,
        col,
        levels=levels,
        num_iter=NUM_ITER_CLR,
        make_quartiles=make_quartiles,
        plot_conf_matrix=False,
        plot_feature_importance=False,
    )

    # Store classification results
    performance_auroc_all_mb[col] = auroc_iters
    performance_auprc_all_mb[col] = auprc_iters
    # performance_precision_all_mb[col] = precision_iters
    # performance_recall_all_mb[col] = recall_iters

    # Process feature importances
    featImp_iters_combined = combine_feature_importances(featImp_iters).set_index(
        "Feature"
    )
    median_featimps_top_n = featImp_iters_combined.median(axis=1).sort_values(
        ascending=False
    )[:TOP_N_FEATS]
    median_featimps_top_n = median_featimps_top_n[median_featimps_top_n > 0]
    median_featimps_top_n.name = col
    featImp_top_all_mb = pd.concat([featImp_top_all_mb, median_featimps_top_n], axis=1)

    # Run regression if applicable
    reg_col = col
    if col == "age_group_2":
        reg_col = "age"

    if col not in ["language", "urbanity", "swiss_citizen", "diet_group"]:
        print(f"Running regression for {reg_col}")
        spearman_corrs = model_feature_regressor_performance(
            meta,
            counts_data,
            reg_col,
            sample_id_col="sample-id",
            num_iter=NUM_ITER_REG,
            verbose=True,
        )
        performance_reg_all_mb[reg_col] = spearman_corrs

    # Save results with per-run tag
    print("\nSaving results...")
    pd.DataFrame(performance_auroc_all_mb).round(2).to_csv(
        f"./xgb_model_results/single_var/auroc__{run_tag}_levels{'-'.join(map(str, diet_levels))}.csv"
    )
    pd.DataFrame(performance_auprc_all_mb).round(2).to_csv(
        f"./xgb_model_results/single_var/auprc__{run_tag}_levels{'-'.join(map(str, diet_levels))}.csv"
    )

    # Save ROC curves
    roc_out = f"./xgb_model_results/single_var/roc_iters/roc__{run_tag}__levels{'-'.join(map(str, levels))}.pkl"
    save_roc_iters(
        roc_out,
        fpr_iters=fpr_iters,
        tpr_iters=tpr_iters,
        roc_auc_iters=auroc_iters,
        meta={
            "target_col": col,
            "levels": levels,
            "num_iter": NUM_ITER_CLR,
            "make_quartiles": make_quartiles,
        },
    )

    # with open(f"./xgb_model_results/precision_data__{run_tag}.pkl", "wb") as f:
    #     pickle.dump(performance_precision_all_mb, f)

    # with open(f"./xgb_model_results/recall_data__{run_tag}.pkl", "wb") as f:
    #     pickle.dump(performance_recall_all_mb, f)

    # pd.DataFrame(performance_reg_all_mb).round(2).to_csv(
    #     f"./xgb_model_results/regressor_performance__{run_tag}.csv"
    # )
    # featImp_top_all_mb.to_csv(f"./xgb_model_results/clr_featImp__{run_tag}.csv")
    # print("Analysis complete!")


if __name__ == "__main__":
    main()
