"""Package the Figure 2 supplementary tables into one Excel workbook (Supplementary Data).

Reads the CSV tables in this folder (analysis/ols_modeling/supplementary, written by
ols_gut_diversity.ipynb and mediation_analysis.ipynb) and writes
Supplementary_Data_Figure2.xlsx to the same folder.

Run:  python analysis/ols_modeling/supplementary/build_supplementary_data.py
"""

import re
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

SUPP = Path(__file__).resolve().parent  # CSV tables written by the notebooks
OUT = SUPP / "Supplementary_Data_Figure2.xlsx"

FONT = "Arial"
EFFECT = "0.0000"
PVAL = "[<0.001]0.00E+00;0.000"
ONE_DEC = "0.0"
GENERAL = "General"

N = 925
COVARIATES = (
    "age, BMI, total energy intake, defecation frequency, gender, language region, urbanity, "
    "smoking status, antibiotic use, sequencing batch and total additive intake"
)

HEI_COMPONENT_LABELS = {
    "total_fruits": "Total fruits",
    "whole_fruits": "Whole fruits",
    "total_vegetables": "Total vegetables",
    "greens_and_beans": "Greens and beans",
    "whole_grains": "Whole grains",
    "dairy": "Dairy",
    "protein_foods": "Total protein foods",
    "seafood_plant_proteins": "Seafood and plant proteins",
    "refined_grains": "Refined grains",
}

MODEL_LABELS = {
    "covariates_only": "Covariates only",
    "covariates_plus_intake_amounts": "Covariates + intake amounts",
    "covariates_plus_consumption_frequencies": "Covariates + consumption frequencies",
}

COVARIATE_LABELS = {
    "age": "Age",
    "bmi": "BMI",
    "energy_kcal_eaten": "Energy intake",
    "defecate_quantity_per_day": "Defecation frequency",
    "total_additive_intake": "Total additive intake",
    "gender": "Gender",
    "language": "Language region",
    "urbanity": "Urbanity",
    "smoking": "Smoking",
    "antibiotics_treatment": "Antibiotic use",
    "batch": "Sequencing batch",
}

LABEL_FIXES = {
    r"\bready to eat\b": "ready-to-eat",
    r"\b(\w+) based\b": r"\1-based",
    r"\bultra processed\b": "ultra-processed",
    r"\bnon (alcoholic|fish|sugary|juice)\b": r"non-\1",
    r"\bgluten free\b": "gluten-free",
    r"\bhigh protein\b": "high-protein",
    r"\byeast leavened\b": "yeast-leavened",
    r"\bcheese containing\b": "cheese-containing",
    r"\brtd\b": "RTD",
    r"\basian\b": "Asian",
}


def food_label(var):
    """'plant_based_milk_alternatives_fg_eaten' -> 'Plant-based milk alternatives'."""
    if var == "fiber_eaten":
        return "Dietary fiber"
    base = var
    for suffix in ("_fg_eaten", "_days_fraction"):
        base = base.removesuffix(suffix)
    text = base.replace("_", " ")
    for pattern, repl in LABEL_FIXES.items():
        text = re.sub(pattern, repl, text)
    return text[:1].upper() + text[1:]


def yes_no(series):
    return series.map({True: "Yes", False: "No"})


def term_label(term, term_type):
    if term_type == "food":
        return food_label(term)
    if term_type == "intercept":
        return "Intercept"
    if "[T." in term:  # categorical level vs reference level
        var, level = term.split("[T.", 1)
        return f"{COVARIATE_LABELS.get(var, var)}: {level.rstrip(']')}"
    return COVARIATE_LABELS.get(term, term)


# ---------------------------------------------------------------- sheets


def sheet_2a():
    d = pd.read_csv(SUPP / "figure2a_single_food_ols.csv")
    return pd.DataFrame({
        "Food": d["exposure_var"].map(food_label),
        "Broad food group": d["broad_food_group"].map(food_label),
        "Broad group split into subgroups": yes_no(d["split_into_subgroups"]),
        "Exposure": d["exposure"],
        "Variable": d["exposure_var"],
        "β (per SD)": d["beta"],
        "SE (HC3)": d["se"],
        "95% CI lower": d["ci_low"],
        "95% CI upper": d["ci_high"],
        "p": d["p"],
        "q (BH)": d["q"],
        "n": d["n"],
        "Model R²": d["r2"],
        "Shown in Figure 2a": yes_no(d["shown_in_figure_2a"]),
    }), {"β (per SD)": EFFECT, "SE (HC3)": EFFECT, "95% CI lower": EFFECT, "95% CI upper": EFFECT,
         "p": PVAL, "q (BH)": PVAL, "Model R²": EFFECT}


def sheet_2b_performance():
    d = pd.read_csv(SUPP / "enet_nested_cv_performance.csv")
    out = pd.DataFrame({
        "Model": d["model"].map(MODEL_LABELS),
        "n": d["n_participants"],
        "Candidate foods": d["n_candidate_foods"],
        "Outer CV": d["outer_cv"],
        "Inner CV": d["inner_cv"].fillna(""),
        "R² per fold, mean": d["r2_fold_mean"],
        "R² per fold, SD": d["r2_fold_sd"],
        "R² per fold, min": d["r2_fold_min"],
        "R² per fold, max": d["r2_fold_max"],
        "R² pooled per repeat, mean": d["r2_pooled_mean"],
        "R² pooled per repeat, SD": d["r2_pooled_sd"],
        "RMSE per fold, mean": d["rmse_fold_mean"],
        "RMSE per fold, SD": d["rmse_fold_sd"],
        "RMSE per fold, min": d["rmse_fold_min"],
        "RMSE per fold, max": d["rmse_fold_max"],
        "RMSE pooled per repeat, mean": d["rmse_pooled_mean"],
        "RMSE pooled per repeat, SD": d["rmse_pooled_sd"],
        "Foods selected per fold, median": d["foods_selected_per_fold_median"],
        "Foods selected per fold, Q1": d["foods_selected_per_fold_q1"],
        "Foods selected per fold, Q3": d["foods_selected_per_fold_q3"],
        "Final model alpha": d["final_alpha"],
        "Final model l1 ratio": d["final_l1_ratio"],
        "Final model foods selected": d["final_n_foods_selected"],
    })
    fmt = {c: EFFECT for c in out.columns if c.startswith(("R²", "RMSE"))}
    fmt.update({"Final model alpha": GENERAL, "Final model l1 ratio": GENERAL})
    return out, fmt


def sheet_2b_comparisons():
    d = pd.read_csv(SUPP / "enet_nested_cv_model_comparisons.csv")
    out = pd.DataFrame({
        "Model": d["model"].map(MODEL_LABELS),
        "Reference": d["reference"].map(MODEL_LABELS),
        "Folds": d["n_folds"],
        "ΔR² per fold, mean": d["delta_r2_fold_mean"],
        "ΔR² per fold, SD": d["delta_r2_fold_sd"],
        "ΔR² per fold, min": d["delta_r2_fold_min"],
        "ΔR² per fold, max": d["delta_r2_fold_max"],
        "ΔR² pooled per repeat, mean": d["delta_r2_pooled_mean"],
        "ΔR² pooled per repeat, SD": d["delta_r2_pooled_sd"],
        "ΔRMSE per fold, mean": d["delta_rmse_fold_mean"],
        "ΔRMSE per fold, SD": d["delta_rmse_fold_sd"],
        "Folds where model is better (%)": d["pct_folds_model_better"],
        "Corrected t": d["corrected_t"],
        "Corrected p": d["corrected_p"],
    })
    fmt = {c: EFFECT for c in out.columns if c.startswith("Δ")}
    fmt.update({"Folds where model is better (%)": ONE_DEC, "Corrected t": "0.00", "Corrected p": PVAL})
    return out, fmt


def sheet_2b_folds():
    d = pd.read_csv(SUPP / "enet_nested_cv_fold_metrics.csv")
    out = pd.DataFrame({
        "Repeat": d["repeat"],
        "Fold": d["fold"],
        "Model": d["model"].map(MODEL_LABELS),
        "R²": d["r2"],
        "RMSE": d["rmse"],
        "n test": d["n_test"],
        "alpha": d["alpha"],
        "l1 ratio": d["l1_ratio"],
        "Foods selected": d["n_foods_selected"],
    })
    return out, {"R²": EFFECT, "RMSE": EFFECT, "alpha": GENERAL, "l1 ratio": GENERAL}


def sheet_2b_coefficients():
    d = pd.read_csv(SUPP / "enet_food_coefficients.csv")
    out = pd.DataFrame({
        "Food": d["amount_variable"].map(food_label),
        "Intake amount: coefficient": d["amount_coef"],
        "Intake amount: selected": yes_no(d["amount_selected"]),
        "Intake amount: outer folds selected (%)": d["amount_selected_pct_outer_folds"],
        "Intake amount: mean coefficient across outer folds": d["amount_coef_mean_outer_folds"],
        "Frequency: coefficient": d["frequency_coef"],
        "Frequency: selected": yes_no(d["frequency_selected"]),
        "Frequency: outer folds selected (%)": d["frequency_selected_pct_outer_folds"],
        "Frequency: mean coefficient across outer folds": d["frequency_coef_mean_outer_folds"],
    })
    fmt = {c: EFFECT for c in out.columns if "coefficient" in c}
    fmt.update({c: ONE_DEC for c in out.columns if c.endswith("(%)")})
    return out, fmt


def sheet_2b_refit():
    d = pd.read_csv(SUPP / "enet_selected_foods_ols_refit.csv")
    out = pd.DataFrame({
        "Model": d["model"].map(MODEL_LABELS),
        "Term": [term_label(t, k) for t, k in zip(d["term"], d["term_type"])],
        "Term type": d["term_type"],
        "Variable": d["term"],
        "Coefficient (per raw unit)": d["coef"],
        "SE (HC3)": d["se_hc3"],
        "95% CI lower": d["ci_low"],
        "95% CI upper": d["ci_high"],
        "p": d["p"],
        "n": d["n"],
        "Model R²": d["r2"],
        "Model adjusted R²": d["adj_r2"],
    })
    fmt = {c: GENERAL for c in ("Coefficient (per raw unit)", "SE (HC3)", "95% CI lower", "95% CI upper")}
    fmt.update({"p": PVAL, "Model R²": EFFECT, "Model adjusted R²": EFFECT})
    return out, fmt


def sheet_2b_profile():
    d = pd.read_csv(SUPP / "figure2b_top_decile_dietary_profile.csv")
    out = pd.DataFrame({
        "Food": d["food_variable"].map(food_label),
        "Top decile: mean intake (g/day)": d["top_decile_mean_intake_g_per_day"],
        "Bottom decile: mean intake (g/day)": d["bottom_decile_mean_intake_g_per_day"],
        "Difference (g/day)": d["difference_g_per_day"],
        "Median portion (g)": d["median_portion_g"],
        "Estimated weekly portions (top decile)": d["estimated_weekly_portions_top_decile"],
        "Higher in top decile": yes_no(d["higher_in_top_decile"]),
        "Shown in Figure 2b": yes_no(d["shown_in_figure_2b"]),
        "OLS refit coefficient (per g/day)": d["ols_refit_coef"],
        "Elastic net coefficient": d["enet_coef"],
        "Elastic net outer folds selected (%)": d["enet_selected_pct_outer_folds"],
    })
    fmt = {c: ONE_DEC for c in out.columns if "(g" in c or "(%)" in c}
    fmt.update({"Estimated weekly portions (top decile)": "0.00",
                "OLS refit coefficient (per g/day)": GENERAL, "Elastic net coefficient": EFFECT})
    return out, fmt


def sheet_2c():
    d = pd.read_csv(SUPP / "mediation_hei_full_vs_leave_out.csv")

    def components(v):
        if pd.isna(v) or not str(v).strip():
            return "None (full HEI-2020)"
        return ", ".join(HEI_COMPONENT_LABELS[c.strip()] for c in str(v).split(","))

    def boot_p(p):  # 1,000 resamples: p = 0 means no resample crossed zero
        return "<0.002" if p == 0 else p

    cols = {
        "Exposure": d["food"].map(food_label),
        "Removed HEI-2020 components": d["removed_hei_components"].map(components),
        "Total effect (c)": d["total"],
    }
    for tag, prefix in (("full_hei", "Full HEI"), ("leave_out", "Reduced HEI")):
        cols.update({
            f"{prefix}: direct effect (c′)": d[f"direct_{tag}"],
            f"{prefix}: indirect effect (a×b)": d[f"indirect_{tag}"],
            f"{prefix}: indirect 95% CI lower": d[f"indirect_{tag}_ci_low"],
            f"{prefix}: indirect 95% CI upper": d[f"indirect_{tag}_ci_high"],
            f"{prefix}: mediated (%)": d[f"pct_mediated_{tag}"],
            f"{prefix}: p (indirect)": d[f"p_{tag}"].map(boot_p),
        })
    out = pd.DataFrame(cols)
    fmt = {c: EFFECT for c in out.columns if "effect" in c or "CI" in c}
    fmt.update({c: ONE_DEC for c in out.columns if c.endswith("(%)")})
    fmt.update({c: "0.000" for c in out.columns if c.endswith("p (indirect)")})
    return out, fmt


SHEETS = [
    ("2a_single_food_OLS", "2a", sheet_2a,
     "Single-food linear models for every food (one model per food and exposure type). β per SD of the exposure "
     "with HC3 standard errors and 95% CI; q is the Benjamini–Hochberg FDR within each exposure type. Figure 2a "
     "shows foods whose 95% CI excludes zero, except broad groups that are split into subgroups."),
    ("2b_CV_performance", "2b", sheet_2b_performance,
     "Nested cross-validated elastic net (10 × repeated 10-fold CV): out-of-sample R² and RMSE for covariates "
     "only, covariates + intake amounts and covariates + consumption frequencies, and the number of foods selected."),
    ("2b_model_comparisons", "2b", sheet_2b_comparisons,
     "Paired comparisons on identical folds: change in R² and RMSE, % of folds where the model is better than "
     "the reference, and Nadeau–Bengio corrected resampled t-test."),
    ("2b_CV_fold_metrics", "2b", sheet_2b_folds,
     "R², RMSE, tuning parameters and number of selected foods for each of the 100 outer folds per model."),
    ("2b_EN_coefficients", "2b", sheet_2b_coefficients,
     "Elastic net coefficients (per SD of the covariate-residualized food) for all 124 candidate foods, with "
     "selection in the final model and the % of outer training folds in which each food was selected."),
    ("2b_OLS_refit", "2b", sheet_2b_refit,
     "OLS refit of covariates plus the elastic net-selected foods (HC3 SE). Coefficients are per unit of the raw "
     "variable and descriptive only (inference after selection). Categorical covariates are levels vs the "
     "reference level. These coefficients define the predicted diversity used for the dietary profile."),
    ("2b_dietary_profile", "2b", sheet_2b_profile,
     "Source data for Figure 2b: mean intake in the top and bottom deciles of predicted Shannon diversity across "
     "50,000 Monte Carlo diets (resampled from the 692 participants within the 1st–99th percentile for all 28 "
     "selected foods), median portion size and estimated weekly portions (7 × top-decile mean ÷ median portion)."),
    ("2c_mediation", "2c", sheet_2c,
     "Mediation through HEI-2020 for every Figure 2a food (intake amount) and dietary fiber. Effects in SD units. "
     "Full HEI: full HEI-2020 as mediator. Reduced HEI: HEI-2020 without the listed components that score the "
     "food (Figure 2c). Indirect 95% CI and p from 1,000 bootstrap resamples (<0.002: no resample crossed zero)."),
]

GENERAL_NOTES = [
    ("Participants", f"n = {N} with complete covariate and dietary data."),
    ("Outcome", "Gut microbial Shannon entropy."),
    ("Covariates", f"All models were adjusted for {COVARIATES}."),
    ("Exposures", "Intake amount: mean daily intake (g/day) over the recorded days. Consumption frequency: "
                  "fraction of recorded days on which the food was consumed."),
]


# ---------------------------------------------------------------- formatting

HEADER_FILL = PatternFill("solid", start_color="D9E1F2")
THIN = Side(style="thin", color="808080")


def write_table(ws, df, formats):
    ws.append(list(df.columns))
    for row in df.itertuples(index=False):
        ws.append([None if (isinstance(v, float) and pd.isna(v)) else v for v in row])

    for cell in ws[1]:
        cell.font = Font(name=FONT, bold=True, size=10)
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(wrap_text=True, vertical="top")
        cell.border = Border(bottom=THIN)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.font = Font(name=FONT, size=10)

    for j, col in enumerate(df.columns, start=1):
        fmt = formats.get(col)
        if fmt:
            for (cell,) in ws.iter_rows(min_row=2, min_col=j, max_col=j):
                if isinstance(cell.value, (int, float)):
                    cell.number_format = fmt
        values = [str(col)] + [str(v) for v in df[col].head(200)]
        width = min(max(len(v) for v in values[1:]) if len(values) > 1 else 8, 40)
        ws.column_dimensions[get_column_letter(j)].width = max(min(len(str(col)), 22), width, 8) + 2

    ws.row_dimensions[1].height = 42
    ws.freeze_panes = "B2"
    ws.auto_filter.ref = ws.dimensions


def write_readme(ws):
    bold = Font(name=FONT, bold=True, size=10)
    normal = Font(name=FONT, size=10)
    wrap = Alignment(wrap_text=True, vertical="top")

    ws["A1"] = "Supplementary Data 1"
    ws["A1"].font = Font(name=FONT, bold=True, size=12)
    ws["A2"] = "Food intake and gut microbial Shannon diversity (Figure 2)"
    ws["A2"].font = Font(name=FONT, italic=True, size=10)

    r = 4
    for key, text in GENERAL_NOTES:
        ws.cell(r, 1, key).font = bold
        c = ws.cell(r, 2, text)
        c.font, c.alignment = normal, wrap
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=3)
        ws.row_dimensions[r].height = 28
        r += 1

    r += 1
    for j, h in enumerate(("Sheet", "Figure", "Content"), start=1):
        c = ws.cell(r, j, h)
        c.font, c.fill, c.border = bold, HEADER_FILL, Border(bottom=THIN)
    for name, fig, _, text in SHEETS:
        r += 1
        ws.cell(r, 1, name).font = normal
        ws.cell(r, 2, fig).font = normal
        c = ws.cell(r, 3, text)
        c.font, c.alignment = normal, wrap
        ws.row_dimensions[r].height = 15 * (len(text) // 95 + 1)

    ws.column_dimensions["A"].width = 24
    ws.column_dimensions["B"].width = 9
    ws.column_dimensions["C"].width = 100


def main():
    wb = Workbook()
    write_readme(wb.active)
    wb.active.title = "README"
    for name, _, build, _ in SHEETS:
        df, formats = build()
        write_table(wb.create_sheet(name), df, formats)
    wb.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
