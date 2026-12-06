library(DirichletMultinomial)
library(lattice)
library(parallel)
library(dplyr)

output_dir <- "./dmm_itemcounts"
dir.create(output_dir, showWarnings = FALSE, recursive = TRUE)

infile <- "../../../data/fg_item_counts_in_users_for_dmm.csv"

df <- read.csv(infile, check.names = FALSE)

# first column should be the user id written by pandas as the index
key_df <- df %>% dplyr::select(1)
colnames(key_df) <- "subject_app_key"

count_df <- df %>% dplyr::select(-1)

# ensure numeric integer counts
count_matrix <- as.matrix(count_df)
storage.mode(count_matrix) <- "numeric"
count_matrix[is.na(count_matrix)] <- 0
count_matrix <- round(count_matrix)
count_matrix[count_matrix < 0] <- 0
storage.mode(count_matrix) <- "integer"

# drop users with 0 total items
rs <- rowSums(count_matrix)
keep <- rs > 0
key_df <- key_df[keep, , drop = FALSE]
count_matrix <- count_matrix[keep, , drop = FALSE]
count_df <- count_df[keep, , drop = FALSE]

k_values <- 1:10

safe_dmn <- function(k) {
  tryCatch(
    dmn(count = count_matrix, k = k, verbose = TRUE),
    error = function(e) e
  )
}

fit <- mclapply(k_values, safe_dmn, mc.preschedule = FALSE)

is_err <- vapply(fit, inherits, logical(1), "error")
if (any(is_err)) {
  message("dmn failed for k = ", paste(k_values[is_err], collapse = ", "))
  for (kk in k_values[is_err]) {
    message("k = ", kk, " error: ", fit[[which(k_values == kk)]]$message)
  }
}

lplc <- rep(NA_real_, length(k_values))
ok <- !is_err
lplc[ok] <- vapply(fit[ok], laplace, numeric(1))

# Save Laplace scores
laplace_scores <- data.frame(k = k_values, laplace_score = lplc)
write.csv(laplace_scores, file.path(output_dir, "laplace_scores_itemcounts.csv"), row.names = FALSE)

# Plot Laplace
pdf(file.path(output_dir, "laplace_plot_itemcounts.pdf"))
plot(k_values, lplc, type = "b", main = "Laplace Score vs. k (food item counts)",
     xlab = "k", ylab = "Laplace Score", pch = 19, col = "blue")
dev.off()

# Save results for successful k
for (k in k_values[ok]) {
  current_fit <- fit[[which(k_values == k)]]
  diet_groups <- mixture(current_fit, assign = TRUE)
  fitted_params <- fitted(current_fit)
  
  out_df <- bind_cols(
    key_df,
    as.data.frame(count_matrix),
    diet_group = diet_groups
  )
  
  write.csv(out_df, file.path(output_dir, sprintf("diet_groups_dmm_k%d.csv", k)), row.names = FALSE)
  write.csv(as.data.frame(fitted_params), file.path(output_dir, sprintf("dmm_fitted_params_k%d.csv", k)), row.names = TRUE)
  
  diet_summary <- out_df %>%
    group_by(diet_group) %>%
    summarise(across(where(is.numeric), mean, na.rm = TRUE))
  
  write.csv(diet_summary, file.path(output_dir, sprintf("diet_summary_k%d.csv", k)), row.names = FALSE)
}
