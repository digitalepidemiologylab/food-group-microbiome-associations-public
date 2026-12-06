import pandas as pd
from food_classification_functions import classify_barcoded_foods
from food_categories import FOOD_CATEGORIES

# ---------- Data Loading ----------

off_df = pd.read_pickle("../../data/openfoodfacts/df_food_openfoodfacts_merged.pkl")
df_food = pd.read_pickle("../../data/df_food_filtered.pkl")

unique_foods = df_food["combined_name"].unique()
barcodes_all = df_food[df_food["barcode"].notna()]["barcode"].unique()

# off_barcodes_present = set(barcodes_all).intersection(set(off_df["barcode"]))


# ---------- Main ----------

if __name__ == "__main__":
    barcoded_results = classify_barcoded_foods(
        off_df=off_df,
        food_categories=FOOD_CATEGORIES,
        model="gpt-5-nano",
        n_runs=5,
        max_workers=8,
    )

    # Convert results dict to DataFrame (one row per food_name)
    df_barcoded = pd.DataFrame.from_dict(barcoded_results, orient="index")
    df_barcoded.index.name = "barcode"
    df_barcoded.reset_index(inplace=True)

    # Save the DataFrame as a CSV file
    df_barcoded.to_csv(
        "./outputs/barcoded_food_group_assignments.csv", index=False, encoding="utf-8"
    )
