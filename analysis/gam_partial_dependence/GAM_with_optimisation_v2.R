## -----------------------------------------
## 1. Libraries
## -----------------------------------------
library(mgcv)
library(dplyr)
library(ggplot2)
output_dir <- "outputs_and_optimisation"

## -----------------------------------------
## 2. Read data
## -----------------------------------------
# Replace with the path to your csv
df <- read.csv("../../data/metadata_files/meta_with_food_subgroups_additives.csv")

## -----------------------------------------
## 3. Basic preprocessing
## -----------------------------------------
# Make sure these names match your columns
df <- df %>%
  mutate(
    urbanity = factor(urbanity),
    language = factor(language),
    gender = factor(gender),
    antibiotics_treatment = factor(antibiotics_treatment),
    smoking = factor(smoking),
    batch    = factor(batch)
  ) %>%
  filter(
    !is.na(urbanity),
    !is.na(language)
  )
df <- droplevels(df)

## -----------------------------------------
## 4. Choose food variables (g/day)
## -----------------------------------------

food_vars <- c('brined_cheese_fg_eaten',
'curd_fg_eaten',
'dark_chocolate_fg_eaten',
'dried_fruit_fg_eaten',
'dry_seasonings_fg_eaten',
'eggs_fg_eaten',
'fish_fg_eaten',
'flavored_milk_drink_fg_eaten',
'fresh_cheese_fg_eaten',
'fresh_whole_fruit_fg_eaten',
'fruit_based_pastries_fg_eaten',
'legumes_fg_eaten',
'mixed_dishes_and_sandwiches_fg_eaten',
'noodles_instant_or_asian_fg_eaten',
'nuts_and_seeds_fg_eaten',
'olives_and_avocado_fg_eaten',
'plain_pasta_fg_eaten',
'plain_yogurt_fg_eaten',
'plant_based_milk_alternatives_fg_eaten',
'protein_milk_or_supplement_fg_eaten',
'pure_juice_fg_eaten',
'salad_dressings_fg_eaten',
'soups_and_broths_fg_eaten',
'vinegar_condiments_fg_eaten',
'white_refined_breads_fg_eaten',
'whole_grain_fg_eaten',
'whole_grain_minimally_processed_fg_eaten',
'wholegrain_or_altgrain_pasta_fg_eaten',
'wine_others_fg_eaten')

# food_vars <- c('carbonated_soft_drinks_fg_eaten',
#                'energy_drinks_fg_eaten',
#                'juices_syrups_fg_eaten',
#                'tea_and_coffee_beverages_fg_eaten',
#                'milk_and_dairy_alternatives_fg_eaten',
#                'yogurts_fg_eaten',
#                'cheese_fg_eaten',
#                'breakfast_cereals_fg_eaten',
#                'bread_fg_eaten',
#                'sweet_bakery_fg_eaten',
#                'savory_bakery_and_crackers_fg_eaten',
#                'chocolates_candies_sweets_fg_eaten',
#                'savory_snacks_fg_eaten',
#                'nuts_and_seeds_fg_eaten',
#                'spreads_and_dips_fg_eaten',
#                'sauces_and_condiments_fg_eaten',
#                'ready_to_eat_meals_fg_eaten',
#                'frozen_desserts_and_ice_cream_fg_eaten',
#                'alcoholic_beverages_fg_eaten',
#                'meat_fg_eaten',
#                'eggs_fg_eaten',
#                'seafood_fg_eaten',
#                'fruits_fg_eaten',
#                'vegetables_fg_eaten',
#                'legumes_fg_eaten',
#                'rice_and_grains_fg_eaten',
#                'vegan_alternatives_fg_eaten',
#                'pasta_and_noodles_fg_eaten',
#                'oils_and_fats_fg_eaten',
#                'soups_and_broths_fg_eaten'
#                )


# food_vars <- c('allium_vegetables_fg_eaten',
# 'brewed_tea_fg_eaten',
# 'carbonated_soft_drinks_fg_eaten',
# 'curd_fg_eaten',
# 'dried_fruit_fg_eaten',
# 'fermented_umami_fg_eaten',
# 'fish_fg_eaten',
# 'flavored_milk_drink_fg_eaten',
# 'fresh_cheese_fg_eaten',
# 'fresh_whole_fruit_fg_eaten',
# 'fruit_based_pastries_fg_eaten',
# 'herbs_fg_eaten',
# 'kombucha_fg_eaten',
# 'leafy_vegetables_fg_eaten',
# 'meat_and_fish_spreads_fg_eaten',
# 'non_alcoholic_alternatives_fg_eaten',
# 'noodles_instant_or_asian_fg_eaten',
# 'nuts_and_seeds_fg_eaten',
# 'olives_and_avocado_fg_eaten',
# 'other_related_beverages_fg_eaten',
# 'other_vegetables_fg_eaten',
# 'plain_pasta_fg_eaten',
# 'plain_yogurt_fg_eaten',
# 'plant_based_milk_alternatives_fg_eaten',
# 'processed_vegetable_dishes_fg_eaten',
# 'protein_milk_or_supplement_fg_eaten',
# 'pure_juice_fg_eaten',
# 'ready_to_eat_meals_fg_eaten',
# 'refined_grain_fg_eaten',
# 'shots_functional_fg_eaten',
# 'soups_and_broths_fg_eaten',
# 'sourdough_fermented_breads_fg_eaten',
# 'spicy_chili_fg_eaten',
# 'sweet_spreads_fg_eaten',
# 'tomato_based_fg_eaten',
# 'white_refined_breads_fg_eaten',
# 'whole_grain_fg_eaten',
# 'wholegrain_or_altgrain_pasta_fg_eaten',
# 'wine_others_fg_eaten',
# 'wine_red_fg_eaten')

## -----------------------------------------
## 5. Build GAM formula programmatically
## -----------------------------------------
# smooth terms for foods
s_terms <- paste0("s(", food_vars, ", k = 4)")

# linear covariates
lin_covars <- c(
  "age",
  "bmi",
  "defecate_quantity_per_day",
  "urbanity",
  "language",
  "gender",
  "antibiotics_treatment",
  "smoking",
  "batch"
)

rhs <- paste(c(s_terms, lin_covars), collapse = " + ")

gam_formula <- as.formula(
  paste("shannon_entropy ~", rhs)
)

print(gam_formula)

## -----------------------------------------
## 6. Fit the mgcv GAM
## -----------------------------------------
set.seed(123)
gam_fit <- gam(
  gam_formula,
  data  = df,
  method = "REML"
)

sink(file.path(output_dir, "gam_model_summary.txt"))
summary(gam_fit)     # edf, F and p for each smooth
sink()

saveRDS(gam_fit, file.path(output_dir, "gam_fit.rds"))

sink(file.path(output_dir, "gam_concurvity_full.txt"))
cat("Concurvity diagnostics for GAM model\n\n")
concurvity(gam_fit, full = TRUE)
sink()

## -----------------------------------------
## 8. Plot Partial dependence for one food group
## -----------------------------------------
make_pd <- function(model,
                    data,
                    food,
                    food_vars,
                    n_points = 100) {
  
  # numeric covariates
  num_covars <- c("age", "bmi", "defecate_quantity_per_day")
  
  # factor covariates
  fac_covars <- c("urbanity", "language", "gender",
                  "antibiotics_treatment", "smoking", "batch")
  
  # start from a single "typical" row
  base <- data %>%
    filter(!is.na(shannon_entropy)) %>%
    slice(1)
  
  # set numeric covariates to their means
  for (v in num_covars) {
    base[[v]] <- mean(data[[v]], na.rm = TRUE)
  }
  
  # set factor covariates to their most frequent level
  for (v in fac_covars) {
    base[[v]] <- names(sort(table(data[[v]]), decreasing = TRUE))[1]
  }
  
  # set other foods to their means
  for (v in food_vars) {
    if (v == food) next
    base[[v]] <- mean(data[[v]], na.rm = TRUE)
  }
  
  # grid for focal food
  rng <- quantile(data[[food]], c(0.01, 0.99), na.rm = TRUE)
  grid <- seq(rng[1], rng[2], length.out = n_points)
  
  newdata <- base[rep(1, n_points), ]
  newdata[[food]] <- grid
  
  preds <- predict(model, newdata = newdata, se.fit = TRUE)
  
  tibble(
    !!food := grid,
    fit    = preds$fit,
    lwr    = preds$fit - 1.96 * preds$se.fit,
    upr    = preds$fit + 1.96 * preds$se.fit
  )
}


plot_pd_and_save <- function(model, data, food, food_vars,
                             outfile = NULL,
                             datafile = NULL,
                             xlabel = NULL,
                             width = 6, height = 5, dpi = 300) {
  
  if (is.null(outfile)) {
    outfile <- file.path(output_dir, "partial_dependence_plots",
                         paste0("partial_dependence_GAM_", food, ".png"))
  }
  
  if (is.null(datafile)) {
    datafile <- file.path(output_dir, "partial_dependence_plots",
                          paste0("partial_dependence_GAM_", food, ".csv"))
  }
  
  if (is.null(xlabel)) {
    clean <- food
    clean <- gsub("fg_eaten", "", clean)
    clean <- gsub("fg eaten", "", clean)
    clean <- gsub("_+", " ", clean)
    clean <- trimws(clean)
    clean <- tools::toTitleCase(clean)
    
    if (food == "total_additive_intake") {
      xlabel <- paste0(clean, " (Exposure/day)")
    } else {
      xlabel <- paste0(clean, " (g/day)")
    }
  }
  
  pd <- make_pd(
    model     = model,
    data      = data,
    food      = food,
    food_vars = food_vars
  )
  
  # save PD data for Python
  pd_out <- pd %>%
    dplyr::mutate(
      food_var = food,
      x = .data[[food]]
    ) %>%
    dplyr::select(food_var, x, fit, lwr, upr)
  
  dir.create(dirname(datafile), showWarnings = FALSE, recursive = TRUE)
  write.csv(pd_out, datafile, row.names = FALSE)
  
  p <- ggplot(pd, aes_string(x = food, y = "fit")) +
    geom_ribbon(aes(ymin = lwr, ymax = upr), alpha = 0.25) +
    geom_line(size = 0.9) +
    labs(x = xlabel, y = "Predicted Shannon entropy") +
    scale_x_continuous(expand = expansion(mult = c(0, 0.01))) +
    theme_minimal(base_size = 14) +
    theme(
      panel.grid = element_blank(),
      axis.text  = element_text(color = "black"),
      panel.border = element_rect(color = "black", fill = NA, linewidth = 0.4)
    )
  
  ggsave(outfile, p, width = width, height = height, dpi = dpi)
  
  return(p)
}


## -----------------------------------------
## 9. Saving plots
## -----------------------------------------

# library(patchwork)
# 
# p1 <- plot_pd_and_save(model = gam_fit, data = df, food = "fruits_fg_eaten", food_vars = food_vars)
# p2 <- plot_pd_and_save(model = gam_fit, data = df, food = "seafood_fg_eaten", food_vars = food_vars)
# p3 <- plot_pd_and_save(model = gam_fit, data = df, food = "total_additive_intake", food_vars = food_vars)
# p4 <- plot_pd_and_save(model = gam_fit, data = df, food = "unsweetened_juices_syrups", food_vars = food_vars)
# p5 <- plot_pd_and_save(model = gam_fit, data = df, food = "white_refined_breads", food_vars = food_vars)
# p6 <- plot_pd_and_save(model = gam_fit, data = df, food = "sweet_bakery_fg_eaten", food_vars = food_vars)
# 
# combined <- (p1 | p2 | p3) /
#   (p4 | p5 | p6) + 
#   plot_annotation(tag_levels = "A") &
#   theme(
#     plot.tag = element_text(face = "bold", size = 16),
#     plot.tag.position = c(0.02, 0.98)
#   )
# 
# ggsave(
#   file.path(output_dir, "partial_dependence_plots", "combined_partial_dependence.png"),
#   combined,
#   width = 12, height = 8, dpi = 300
# )

library(patchwork)

# Extract smooth terms and select top 6 by significance (prioritizing non-linear)
s_tab <- as.data.frame(summary(gam_fit)$s.table)
s_tab$food <- gsub("^s\\((.*)\\)$", "\\1", rownames(s_tab))
s_tab <- s_tab[s_tab$food %in% food_vars, ]
s_tab <- s_tab[order(-(s_tab$edf > 1.5), s_tab$`p-value`), ]
top6 <- head(s_tab$food, 6)

# Generate and combine plots
plots <- lapply(top6, function(f) plot_pd_and_save(gam_fit, df, f, food_vars))
combined <- (plots[[1]] | plots[[2]] | plots[[3]]) / (plots[[4]] | plots[[5]] | plots[[6]]) +
  plot_annotation(tag_levels = "A") &
  theme(plot.tag = element_text(face = "bold", size = 16), plot.tag.position = c(0.02, 0.98))

ggsave(file.path(output_dir, "partial_dependence_plots", "combined_partial_dependence_auto.png"),
       combined, width = 12, height = 8, dpi = 300)

#####################################################################
#####################################################################
# ## -----------------------------------------
# ## Realistic "best observed diets" approach
# ## -----------------------------------------
#####################################################################
#####################################################################
rank_dir <- file.path(output_dir, "realistic_ranking")

num_covars <- c("age", "bmi", "defecate_quantity_per_day")
fac_covars <- c("urbanity","language","gender","antibiotics_treatment","smoking","batch")

ref_row <- df %>%
  dplyr::filter(!is.na(shannon_entropy)) %>%
  dplyr::slice(1)

ref_row[num_covars] <- lapply(num_covars, function(v) mean(df[[v]], na.rm = TRUE))
names(ref_row[num_covars]) <- num_covars

for (v in fac_covars) {
  ref_row[[v]] <- names(sort(table(df[[v]]), decreasing = TRUE))[1]
}

df_scored_foodonly <- df %>%
  dplyr::filter(!is.na(shannon_entropy)) %>%
  dplyr::mutate(pred_shannon_foodonly = {
    nd <- ref_row[rep(1, dplyr::n()), ]
    nd[food_vars] <- cur_data()[food_vars]
    as.numeric(predict(gam_fit, newdata = nd, type = "response"))
  })

df_ranked_foodonly <- df_scored_foodonly %>%
  dplyr::arrange(dplyr::desc(pred_shannon_foodonly)) %>%
  dplyr::mutate(
    rank = dplyr::row_number(),
    pct_rank = rank / dplyr::n()
  )

write.csv(
  df_ranked_foodonly %>%
    dplyr::select(pred_shannon_foodonly, rank, pct_rank),
  file.path(rank_dir, "row_level_predictions_foodonly.csv"),
  row.names = FALSE
)

#####################################################################

top_frac <- 0.05

## 4) Summarize median intake pattern (top n% vs overall)
summ_median <- function(dat, vars) {
  tibble(
    food = vars,
    median = sapply(vars, function(v) median(dat[[v]], na.rm = TRUE)),
    q25    = sapply(vars, function(v) quantile(dat[[v]], 0.25, na.rm = TRUE)),
    q75    = sapply(vars, function(v) quantile(dat[[v]], 0.75, na.rm = TRUE)),
    mean   = sapply(vars, function(v) mean(dat[[v]], na.rm = TRUE))
  )
}

df_top_foodonly <- df_ranked_foodonly %>%
  dplyr::filter(pct_rank <= top_frac)

overall_pattern_foodonly <- summ_median(df_ranked_foodonly, food_vars) %>%
  dplyr::rename(
    overall_median = median,
    overall_q25 = q25,
    overall_q75 = q75,
    overall_mean = mean
  )

top_pattern_foodonly <- summ_median(df_top_foodonly, food_vars) %>%
  dplyr::rename(
    top_median = median,
    top_q25 = q25,
    top_q75 = q75,
    top_mean = mean
  )

pattern_compare_foodonly <- overall_pattern_foodonly %>%
  dplyr::left_join(top_pattern_foodonly, by = "food") %>%
  dplyr::mutate(
    median_ratio = ifelse(overall_median == 0, NA_real_, top_median / overall_median),
    median_diff  = top_median - overall_median
  ) %>%
  dplyr::arrange(dplyr::desc(median_diff))

write.csv(
  pattern_compare_foodonly,
  file.path(rank_dir, "median_intake_pattern_toppct_foodonly_vs_overall.csv"),
  row.names = FALSE
)

top_plot <- pattern_compare_foodonly %>%
  dplyr::filter(!is.na(median_diff)) %>%
  dplyr::slice_max(median_diff, n = 12)

ggplot(top_plot, aes(x = reorder(food, median_diff), y = median_diff)) +
  geom_col() +
  coord_flip() +
  labs(
    x = NULL,
    y = "Median difference (top n% minus overall, g/day)",
    title = "Food pattern associated with highest predicted Shannon (food-only)"
  ) +
  theme_minimal(base_size = 14)


