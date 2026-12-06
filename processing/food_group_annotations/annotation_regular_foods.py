import pandas as pd
from food_classification_functions import classify_regular_foods
from food_categories import FOOD_CATEGORIES

# ---------- Data Loading ----------

df_food = pd.read_pickle("../../data/df_food_filtered.pkl")

# Get unique foods that don't have barcodes (regular foods)
unique_foods = df_food["combined_name"].unique()

print(f"Found {len(unique_foods)} unique regular foods to classify")

# ---------- Main ----------

if __name__ == "__main__":
    # Classify regular foods (without barcodes)
    regular_results = classify_regular_foods(
        unique_foods=unique_foods,
        food_categories=FOOD_CATEGORIES,
        model="gpt-5-nano",
        n_runs=5,
        max_workers=8,
    )

    # Convert results dict to DataFrame (one row per food_name)
    df_regular = pd.DataFrame.from_dict(regular_results, orient="index")
    df_regular.index.name = "food_name"
    df_regular.reset_index(inplace=True)

    # Save the DataFrame as a CSV file
    df_regular.to_csv(
        "./outputs/regular_food_group_assignments.csv", index=False, encoding="utf-8"
    )

    print(f"Classification completed for {len(regular_results)} regular foods")
    print("Results saved to ./outputs/regular_food_group_assignments.csv")
