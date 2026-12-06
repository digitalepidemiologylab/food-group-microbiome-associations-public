FOOD_CATEGORIES = [
    "carbonated_soft_drinks",
    "energy_drinks",
    "juices_syrups",
    "tea_and_coffee_beverages",
    "milk_and_dairy_alternatives",
    "yogurts",
    "cheese",
    "breakfast_cereals",
    "bread",
    "sweet_bakery",
    "savory_bakery_and_crackers",
    "chocolates_candies_sweets",
    "savory_snacks",
    "nuts_and_seeds",
    "spreads_and_dips",
    "sauces_and_condiments",
    "ready_to_eat_meals",
    "frozen_desserts_and_ice_cream",
    "alcoholic_beverages",
    "meat",
    "eggs",
    "seafood",
    "fruits",
    "vegetables",
    "legumes",
    "rice_and_grains",
    "vegan_alternatives",
    "pasta_and_noodles",
    "oils_and_fats",
    "water",
    "soups_and_broths",
    "others",
]

FOOD_SUB_CATEGORIES = [
    "white_refined_breads",
    "natural_yogurts",
    "sweetened_yogurts",
    "unsweetened_juices_syrups",
    "sandwiches_wraps",
    "italian_pasta",
    "stuffed_pasta",
    "wholegrain_legume_pasta",
    "potato_based_dumpling",
    "asian_noodles",
]

NUTRIENT_VARS = [
    "energy_kcal_eaten",
    "eaten_quantity_in_gram",
    "carb_eaten",
    "fat_eaten",
    "protein_eaten",
    "fiber_eaten",
    "alcohol_eaten",
    "beta_carotene_eaten",
    "calcium_eaten",
    "cholesterol_eaten",
    "fatty_acids_monounsaturated_eaten",
    "fatty_acids_polyunsaturated_eaten",
    "fatty_acids_saturated_eaten",
    "folate_eaten",
    "iron_eaten",
    "magnesium_eaten",
    "niacin_eaten",
    "pantothenic_acid_eaten",
    "phosphorus_eaten",
    "potassium_eaten",
    "salt_eaten",
    "sodium_eaten",
    "sugar_eaten",
    "vitamin_b1_eaten",
    "vitamin_b12_eaten",
    "vitamin_b2_eaten",
    "vitamin_b6_eaten",
    "vitamin_c_eaten",
    "vitamin_d_eaten",
    "vitamin_e_activity_eaten",
    "zinc_eaten",
]

ADDITIVE_VARS = [
    "total_additive_intake",
    "sweeteners_glazing_agents",
    "thickeners_stabilizers_emulsifiers_gelling_agents",
    "colorants",
    "ph_regulators_anti_caking_leavening_agents",
    "preservatives_antioxidants",
]

DIVERSITY_VARS = [
    "shannon_entropy",
    "faith_pd",
    "observed_features",
    "pielou_evenness",
]

# broad_food_colors = {
#     "alcoholic_beverages": "#722F37",  # wine red
#     "bread": "#D4A574",  # tan/wheat
#     "cheese": "#FFD700",  # golden yellow
#     "chocolates_candies_sweets": "#8B4513",  # chocolate brown
#     "fruits": "#FF6B6B",  # fruity coral
#     "juices_syrups": "#FFA500",  # orange
#     "meat": "#CD5C5C",  # indian red
#     "milk_and_dairy_alternatives": "#87CEEB",  # light blue (milk carton vibe)
#     "pasta_and_noodles": "#F0DC82",  # pale golden
#     "rice_and_grains": "#C9B896",  # grain beige
#     "sauces_and_condiments": "#DC143C",  # crimson/ketchup
#     "seafood": "#4682B4",  # steel blue/ocean
#     "spreads_and_dips": "#DEB887",  # burlywood/hummus
#     "sweet_bakery": "#FFB6C1",  # light pink/frosting
#     "tea_and_coffee_beverages": "#6F4E37",  # coffee brown
#     "vegetables": "#228B22",  # forest green
#     "yogurts": "dimgray",
#     "unclassified": "#000000",  # black
#     "nuts_and_seeds": "sienna",
#     "legumes": "darksalmon",
#     "eggs": "darkgray",
#     "soups_and_broths": "springgreen",
# }

broad_food_colors = {
    "alcoholic_beverages": "#722F37",  # wine red (keep)
    "bread": "#D4A574",  # tan/wheat (keep)
    "cheese": "#FFD700",  # golden yellow (keep)
    "chocolates_candies_sweets": "purple",  # "#4A2C2A",  # darker chocolate
    "fruits": "#E83890",  # magenta/berry pink
    "juices_syrups": "#FFA500",  # orange (keep)
    "meat": "#A52A2A",  # brown-red/maroon
    "milk_and_dairy_alternatives": "#87CEEB",  # light blue (keep)
    "pasta_and_noodles": "#E8D44D",  # brighter yellow
    "rice_and_grains": "#A89F91",  # cooler gray-beige
    "sauces_and_condiments": "#DC143C",  # crimson (keep)
    "seafood": "#4682B4",  # steel blue (keep)
    "spreads_and_dips": "#C68E17",  # golden brown/peanut butter
    "sweet_bakery": "#FFB6C1",  # light pink (keep)
    "tea_and_coffee_beverages": "#6F4E37",  # coffee brown (keep)
    "vegetables": "#228B22",  # forest green (keep)
    "yogurts": "#D9D2C5",  # darker cream/beige
    "unclassified": "#000000",  # black (keep)
    "nuts_and_seeds": "#8B7355",  # lighter tan-brown
    "legumes": "#8B4513",  # saddle brown (earthy, bean-like)
    "eggs": "#9370DB",  # medium purple
    "soups_and_broths": "#20B2AA",  # light sea green
    # "oils_and_fats": "#808000",  # olive (evokes olive oil)
    # "savory_snacks": "#FF7F50",  # coral (warm, snacky)
    # "savory_bakery_and_crackers": "#BC8F8F",  # rosy brown (baked goods)
    # "ready_to_eat_meals": "#708090",  # slate gray (neutral for mixed foods)
}
