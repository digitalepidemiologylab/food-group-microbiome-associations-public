import os

food_colors = {
    "alcoholic_beverages_fg_eaten": "#722F37",  # wine red
    "bread_fg_eaten": "#D4A574",  # tan/wheat
    "cheese_fg_eaten": "#FFD700",  # golden yellow
    "chocolates_candies_sweets_fg_eaten": "#8B4513",  # chocolate brown
    "fruits_fg_eaten": "#FF6B6B",  # fruity red/coral
    "juices_syrups_fg_eaten": "#FFA500",  # orange
    "meat_fg_eaten": "#CD5C5C",  # indian red
    "milk_and_dairy_alternatives_fg_eaten": "#F5F5DC",  # cream/beige
    "pasta_and_noodles_fg_eaten": "#F4E04D",  # pale yellow
    "rice_and_grains_fg_eaten": "#C9B896",  # grain beige
    "sauces_and_condiments_fg_eaten": "#DC143C",  # crimson
    "seafood_fg_eaten": "#4682B4",  # steel blue
    "spreads_and_dips_fg_eaten": "#DEB887",  # burlywood
    "sweet_bakery_fg_eaten": "#FFB6C1",  # light pink
    "tea_and_coffee_beverages_fg_eaten": "#6F4E37",  # coffee brown
    "vegetables_fg_eaten": "#228B22",  # forest green
    "yogurts_fg_eaten": "#FFF8E7",  # off-white/cream
}


def process_string(
    s,
    ignore_vars=[
        "PDI_Quintile",
        "hPDI_Quintile",
        "HEI",
        "BMI",
    ],
    newLineSep=7,
    replace_and=False,
):
    if s in ignore_vars:
        return s
    if s == "defecate_quantity_per_day":
        return "Defecation Frequency"
    if s == "bmi":
        return "BMI"
    if s == "age_group_2":
        return "Age Group"
    s = s.replace("_fg", "")
    # Step 1 & 2: Split the string by "_" and replace "_" with a space, then capitalize the first letter
    parts = s.replace("_eaten", "").split("_")
    # capitalized_parts = [part.capitalize() for part in parts]
    capitalized_parts = [part[0].upper() + part[1:] if part else "" for part in parts]

    # Step 3: If there are more than 3 items, insert "\n" in the middle
    if newLineSep and len(capitalized_parts) > newLineSep and "CV" not in s:
        mid_index = len(capitalized_parts) // 2
        processed_string = (
            " ".join(capitalized_parts[:mid_index])
            + "\n"
            + " ".join(capitalized_parts[mid_index:])
        )
    elif "CV" in s:
        processed_string = (
            capitalized_parts[0] + " (" + " ".join(capitalized_parts[1:]) + ")"
        )
    else:
        processed_string = " ".join(capitalized_parts)

    if "Ph " in processed_string:
        processed_string = processed_string.replace("Ph ", "pH ")

    if replace_and:
        processed_string = processed_string.replace("And", "&")

    return processed_string


def fetch_folders(directory):
    """
    Fetches all folders within the specified directory.

    Parameters:
    directory (str): The path to the directory to search for folders.

    Returns:
    List[str]: A list of folder names within the specified directory.
    """
    try:
        # Get the list of all items in the specified directory
        all_items = os.listdir(directory)
        # Filter and return only the directories
        folders = [
            item for item in all_items if os.path.isdir(os.path.join(directory, item))
        ]
        return folders
    except FileNotFoundError:
        print(f"The directory {directory} does not exist.")
        return []
    except PermissionError:
        print(f"Permission denied to access {directory}.")
        return []
