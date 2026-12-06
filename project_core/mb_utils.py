import pandas as pd
from skbio.stats.composition import clr  # type: ignore
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

from project_core.paths import MICROBIOME_DIR
from project_core.utils import process_string
from scipy.stats import pearsonr


########################################################
# Loading Taxonomy, Prevalence, and ASV names data for the ASV
########################################################
path_asv_taxonomy = MICROBIOME_DIR / "taxonomy.tsv"

otuID_taxonomy = pd.read_csv(path_asv_taxonomy, sep="\t", index_col=0)

# make dictionary of taxonomy
taxonomy_dict = {index: row["Taxon"] for index, row in otuID_taxonomy.iterrows()}

prevalence = pd.read_csv(
    MICROBIOME_DIR / "prevalence_microbes.csv",
).set_index("#OTU ID")
prevalence = pd.Series(
    prevalence["0"].values, index=prevalence.index
)  # make series of prevalence

dict_ASV_names = dict(
    zip(
        prevalence.sort_values(ascending=False).index,
        ["ASV_" + str(i) for i in range(len(prevalence))],
    )
)

########################################################
# Utility functions
########################################################


def transform_counts_data(counts_data, method="clr", pseudocount=None, log_base="e"):
    """
    Transform a feature table.

    Parameters
    ----------
    counts_data : pd.DataFrame
        Samples x Features table (rows are samples after your .T).
    method : str
        'clr' (for read counts compositional analysis) OR
        'log1p' (useful for PICRUSt continuous predicted abundances) OR
        'relative_abundance'.
    pseudocount : float or None
        Only used for 'clr'. If None, uses a small data-driven value.
    log_base : str
        'e' for natural log, '10' for log10. Only used for 'log1p'.

    Returns
    -------
    pd.DataFrame
    """
    if method == "clr":
        df = counts_data.copy()

        if pseudocount is None:
            # small, data-driven pseudocount: half of the smallest positive value
            positive = df.to_numpy()
            positive = positive[positive > 0]
            if positive.size == 0:
                raise ValueError("CLR transform requires at least one positive value.")
            pseudocount = 0.5 * positive.min()

        df = df + pseudocount

        df_mb = pd.DataFrame(
            clr(df), index=counts_data.index, columns=counts_data.columns
        )

    elif method == "log1p":
        if log_base == "e":
            df_mb = np.log1p(counts_data)
        elif log_base == "10":
            df_mb = np.log10(counts_data + 1.0)
        else:
            raise ValueError("Invalid log_base. Choose 'e' or '10'.")

    elif method == "relative_abundance":
        df_mb = counts_data.div(counts_data.sum(axis=1), axis=0)

    else:
        raise ValueError(
            "Invalid method. Choose 'clr', 'log1p', or 'relative_abundance'."
        )

    return df_mb


def preprocess_picrust_data(df, data_type, method="log1p", min_prev=0.10, min_var=1e-8):
    """
    Preprocess pathway data by:
    - transforming counts data
    - filtering pathways by minimum prevalence
    - filtering by minimum variance

    Returns prevalence indexed by ORIGINAL pathway names.
    """
    data_transformed = transform_counts_data(df, method=method)

    id_dict = {
        p: f"{data_type}_" + str(e) for e, p in enumerate(data_transformed.columns)
    }
    rev_id_dict = {v: k for k, v in id_dict.items()}

    data_transformed.columns = data_transformed.columns.map(id_dict)

    is_nonzero = data_transformed.ne(0)
    prevalence = is_nonzero.mean(axis=0)

    keep_features = prevalence >= min_prev
    data_transformed_filt = data_transformed.loc[:, keep_features].copy()
    prevalence_filt = prevalence.loc[keep_features].copy()

    data_transformed_filt = data_transformed_filt.loc[
        :, data_transformed_filt.var(axis=0) > min_var
    ]
    prevalence_filt = prevalence_filt.loc[data_transformed_filt.columns]

    prevalence_filt.index = prevalence_filt.index.map(rev_id_dict)

    return data_transformed_filt, id_dict, rev_id_dict, prevalence_filt


def taxonID_shortName(featureID, level="genus"):
    """
    Shorten the name of a taxa to the genus or species level if possible.
    """
    taxa_name = otuID_taxonomy.loc[featureID].values[0].replace("; ", ";")
    asv_id = dict_ASV_names[featureID]

    regular = shorten_taxa_name(extract_taxa_name(taxa_name, level))
    # regular = regular + " (" + asv_id + ")"
    regular = asv_id + " (" + regular + ")"

    if (
        regular.startswith("g__COE1")
        or regular.startswith("s__UBA")
        or regular.startswith("g__G11")
        or regular.startswith("g__C-53")
    ):
        return shorten_taxa_name(extract_taxa_name(taxa_name, "family")) + ";" + regular
    elif (
        regular.startswith("s__CAG")
        or regular.startswith("s__PeH")
        or regular.startswith("g__SFM")
        or regular.startswith("s__QALR01")
    ):
        return shorten_taxa_name(extract_taxa_name(taxa_name, "order")) + ";" + regular

    return regular


def shorten_taxa_name(taxa_name):
    """
    Shorten the name of a taxa to the genus or species level if possible.
    """
    if taxa_name.startswith("species__"):
        return taxa_name.split("__")[1]
    elif taxa_name.startswith("genus__"):
        return taxa_name.split("__")[1]
    elif taxa_name.startswith("family__"):
        return taxa_name.split("__")[1]
    else:
        return taxa_name


def extract_taxa_name(taxonomy_string, level="species"):
    """
    Extracts the name at a specified taxa level from a taxonomy string.
    If the name at that level is absent, it searches higher levels until a name is found.
    """
    # Define the order of levels to facilitate searching upwards
    levels_order = ["domain", "phylum", "class", "order", "family", "genus", "species"]
    levels_abbr = {
        "domain": "d",
        "phylum": "p",
        "class": "c",
        "order": "o",
        "family": "f",
        "genus": "g",
        "species": "s",
    }

    # Split the taxonomy string into components
    taxa_parts = taxonomy_string.split(";")

    # Dictionary to hold each part of the taxonomy with its level as key
    taxa_dict = {}
    for part in taxa_parts:
        taxa_level, _, taxa_name = part.partition("__")
        if taxa_level:  # Check that taxa_level is not empty
            taxa_dict[taxa_level[0]] = taxa_name

    # Search for the desired level and upwards if necessary
    level_abbr = levels_abbr.get(level, "")  # noqa: F841
    for i in range(levels_order.index(level), -1, -1):
        current_level = levels_order[i]
        if (
            levels_abbr[current_level] in taxa_dict
            and taxa_dict[levels_abbr[current_level]]
        ):
            return (
                f"{levels_abbr[current_level]}__{taxa_dict[levels_abbr[current_level]]}"
            )

    return "Name not found"


def extract_taxonomy_mapping(dataframe, taxonomy_level, taxon_type="regular"):
    """
    Extracts taxonomy mapping from index strings to a specified taxonomy level.

    Parameters:
    - dataframe: pandas DataFrame with index containing taxonomy strings.
    - taxonomy_level: string, one of 'family', 'class', 'order' indicating the desired taxonomy level.

    Returns:
    - A dictionary mapping full taxonomy strings to their specified taxonomy level.
    """
    taxonomy_level_prefix = {
        "family": "f__",
        "class": "c__",
        "order": "o__",
    }

    # Check if the requested taxonomy level is valid
    if taxonomy_level not in taxonomy_level_prefix:
        raise ValueError(
            f"Invalid taxonomy level: {taxonomy_level}. Choose from 'family', 'class', 'order'."
        )

    prefix = taxonomy_level_prefix[taxonomy_level]
    taxonomy_mapping = {}

    for index_string in dataframe.index:

        if taxon_type == "ASV":
            featureID = index_string
            index_string = otuID_taxonomy.loc[index_string].values[0].replace("; ", ";")

        # Split the string into components based on semicolons
        components = index_string.split(";")

        # Extract the component that starts with the prefix corresponding to the desired taxonomy level
        taxonomy_component = next(
            (component for component in components if component.startswith(prefix)),
            None,
        )

        # Map the full string to the extracted taxonomy component
        # If the component is not found, you can choose to handle it as you see fit (e.g., map to 'Unknown')
        if taxon_type == "ASV":
            taxonomy_mapping[featureID] = (
                taxonomy_component if taxonomy_component else "Unknown"
            )
        else:
            taxonomy_mapping[index_string] = (
                taxonomy_component if taxonomy_component else "Unknown"
            )

    return taxonomy_mapping


def extract_taxonomy_level(taxonomy_str, level):
    """
    Extracts the taxonomy information at a specified level from a given taxonomy string.

    Parameters:
    - taxonomy_str (str): The taxonomy string to be searched.
    - level (str): The taxonomy level to extract (e.g., 'd', 'p', 'c', 'o', 'f', 'g', 's').

    Returns:
    - str: The name of the taxonomy at the specified level, or an empty string if not found.
    """
    # Split the taxonomy string into parts
    parts = taxonomy_str.split(";")

    # Search for the desired level
    for part in parts:
        if part.startswith(level + "__"):
            # Extract and return the taxonomy name without the level prefix
            return part.split("__")[1]
    # Return an empty string if the level is not found
    return ""


def _unpack_hdi_and_filter(df, col):
    df[["lower", "upper"]] = df[col].str.split(",", expand=True)
    # remove ( from lower and ) from upper and convert to float
    df.lower = df.lower.str[1:].astype("float")
    df.upper = df.upper.str[:-1].astype("float")

    df["credible"] = np.where((df.lower > 0) | (df.upper < 0), "yes", "no")

    df.upper = df.upper - df[col.replace("hdi", "mean")]
    df.lower = df[col.replace("hdi", "mean")] - df.lower

    return df


def _get_top_n_feats(df, n):
    if df.shape[0] < 2 * n:
        df_for_display = df
    else:
        bottomn = df[:n]
        topn = df[-n:]
        df_for_display = pd.concat([bottomn, topn])

    return df_for_display


def _display_top_n_feats(df, n, yvar, xvar, xlab, ylab, title):
    if df.shape[0] < 2 * n:
        df_for_display = df
    else:
        bottomn = df[:n]
        topn = df[-n:]
        df_for_display = pd.concat([bottomn, topn])

    # Create color list based on x values
    colors = ["darkorange" if x < 0 else "purple" for x in df_for_display[xvar]]

    # Plot points with colors
    sns.stripplot(data=df_for_display, y=yvar, x=xvar, palette=colors)

    # Plot error bars with colors for each point
    for idx, row in df_for_display.iterrows():
        color = "darkorange" if row[xvar] < 0 else "purple"
        plt.errorbar(
            x=row[xvar],
            y=row[yvar],
            xerr=[[row["lower"]], [row["upper"]]],
            ls="none",
            color=color,
            alpha=0.5,
        )

    plt.grid(axis="y", color="grey", linestyle="--", linewidth=0.3)
    plt.axvline(x=0, color="grey", linestyle="--", linewidth=0.8)
    plt.ylabel("")
    plt.xlabel(xlab, fontsize=12)
    plt.title(title)


def birdman_plot_single_var(
    df_inf,
    var,
    action="plot",
    n=50,
    plot_path=None,
    annotate_plot_args={"textpos": (0.3, 0.95), "text": ""},
    figsize=(6, 10),
):
    sub_df = _unpack_hdi_and_filter(df_inf, var + "_hdi")
    sub_df.rename_axis(index="Feature", inplace=True)
    sub_df = sub_df.sort_values(by=var + "_mean")
    # print("Filtered Shape: " + str(sub_df.loc[sub_df["credible"] == "yes"].shape))

    xlab = "Mean Effect Size for " + process_string(var)  # e.g. var = "host_age[T.34]_"
    ylab = "Features"
    df_for_display = sub_df.reset_index()
    df_for_display = df_for_display.loc[df_for_display.credible == "yes"]

    if action == "plot":
        df_for_display["Feature"] = df_for_display["Feature"].map(
            lambda i: taxonID_shortName(i, level="species")
        )
        fig, ax = plt.subplots(figsize=figsize)
        _display_top_n_feats(
            df_for_display,
            n,
            "Feature",
            var + "_mean",
            xlab,
            ylab,
            process_string(var) + f" (Top {n} and Bottom {n} Features)",
        )
        ax.text(
            annotate_plot_args["textpos"][0],
            annotate_plot_args["textpos"][1],
            annotate_plot_args["text"],
            transform=ax.transAxes,
            fontsize=16,
            fontweight="bold",
            va="top",
            ha="left",
        )
        if plot_path is not None:
            plt.savefig(plot_path, dpi=300, bbox_inches="tight")
            plt.close()
    elif action == "get_top_n":
        return _get_top_n_feats(df_for_display, n)
    else:
        raise ValueError("Invalid action")


def compute_log_ratios_using_significant_features(
    counts_data, var, significant_feats, meta, var_list
):
    """
    Compute log ratios using significant features.

    Parameters:
    counts_data (pd.DataFrame): The counts data.
    significant_feats (pd.DataFrame): The significant features.
    var (str): The variable to compute log ratios for.
    meta (pd.DataFrame): The metadata.

    Returns:
    log_ratios (pd.DataFrame): A DataFrame with log ratios for each feature and sample.
    corr (float): The pearson correlation between the log ratios and the variable.
    corr_dict (dict): A dictionary with the pearson correlation and p-value between the log ratios and each variable in var_list.
    """

    numerator_asvs = significant_feats[significant_feats[f"{var}_mean"] > 0][
        "Feature"
    ].values
    denominator_asvs = significant_feats[significant_feats[f"{var}_mean"] < 0][
        "Feature"
    ].values
    numerdata = counts_data.T.loc[numerator_asvs].sum(axis=0)
    denomdata = counts_data.T.loc[denominator_asvs].sum(axis=0)

    # Removing samples with 0 from numerdata and denomdata
    numerdata = numerdata[numerdata > 0]
    denomdata = denomdata[denomdata > 0]

    common_samples = numerdata.index.intersection(denomdata.index).intersection(
        meta["sample-id"].values
    )

    if len(common_samples) == 0:
        return None, None, None, None, None

    numerdata = numerdata.loc[common_samples]
    denomdata = denomdata.loc[common_samples]

    # Compute Log Ratios
    log_ratios = np.log10(numerdata / denomdata)
    log_ratios = log_ratios.to_frame().reset_index()
    log_ratios.columns = ["sample-id", "Log Ratio"]
    log_ratios = log_ratios.merge(meta, on="sample-id")

    # Find pearson correlation between log_ratios and Var
    corr, pval = pearsonr(log_ratios["Log Ratio"], log_ratios[var])
    print(
        f"Common Samples: {common_samples.shape}",
        f"\t Pearson Correlation {var}:",
        round(corr, 2),
        f"\t P-value: {pval:.2e}",
    )

    corr_dict = {}
    for v in var_list:
        corr_stat, p_val = pearsonr(log_ratios["Log Ratio"], log_ratios[v])
        corr_dict[v] = {"correlation": corr_stat, "pvalue": p_val}

    return log_ratios, corr, corr_dict, numerator_asvs, denominator_asvs
