library(ggplot2)
library(dplyr)
library(RColorBrewer)

# -------------------------
# Paths
# -------------------------
meta_path <- "../../../data/metadata_files/meta_dmm_diet_groups.csv"
distance_matrix_path <- "../../../data/microbiome/unweighted_unifrac_distance_matrix.tsv"

out_dir_fig <- "../../figures/dmm_diets"
if (!dir.exists(out_dir_fig)) dir.create(out_dir_fig, recursive = TRUE)

out_fig_pcoa <- file.path(out_dir_fig, "pcoa_dmm_diet_groups.png")

# -------------------------
# Load metadata
# -------------------------
meta <- read.csv(meta_path, check.names = FALSE)
meta <- meta[, names(meta) != "", drop = FALSE]
meta$sample.id <- as.character(meta[["sample-id"]])

# -------------------------
# Load distance matrix + compute PCoA
# -------------------------
beta_dist_tbl <- read.table(distance_matrix_path, sep = "\t", header = TRUE, row.names = 1, check.names = FALSE)
beta_dist <- as.dist(beta_dist_tbl)

pcoa_results <- ape::pcoa(beta_dist)
pcoa_df <- as.data.frame(pcoa_results$vectors)
pcoa_df$sample.id <- rownames(pcoa_df)

# -------------------------
# Merge
# -------------------------
plot_df <- pcoa_df %>%
  inner_join(meta, by = "sample.id")

if (nrow(plot_df) == 0) {
  stop("No overlapping samples between PCoA and metadata. Check sample IDs.")
}

if (!("diet_group" %in% colnames(plot_df))) stop("Missing diet_group in metadata.")

plot_df$diet_group <- factor(plot_df$diet_group)

# -------------------------
# PERMANOVA
# -------------------------
library(vegan)
ids <- intersect(rownames(beta_dist_tbl), plot_df$sample.id)
dist_sub <- as.dist(beta_dist_tbl[ids, ids])
meta_sub <- plot_df[match(ids, plot_df$sample.id), , drop = FALSE]

set.seed(1)
perm_res <- adonis2(dist_sub ~ diet_group, data = meta_sub, permutations = 999)
print(perm_res)

# -------------------------
# Betadisper (homogeneity of dispersions)
# -------------------------
bd <- betadisper(dist_sub, meta_sub$diet_group)
anova(bd)
permutest(bd, permutations = 999)

# -------------------------
# Group medians for centroids
# -------------------------
medians <- plot_df %>%
  group_by(diet_group) %>%
  summarise(
    Axis.1 = median(Axis.1, na.rm = TRUE),
    Axis.2 = median(Axis.2, na.rm = TRUE),
    .groups = "drop"
  )

# -------------------------
# Plot
# -------------------------
n_groups <- length(unique(plot_df$diet_group))

# Choose a qualitative palette based on number of groups
if (n_groups <= 8) {
  pal <- brewer.pal(max(3, n_groups), "Set2")[1:n_groups]
} else {
  pal <- colorRampPalette(brewer.pal(8, "Set2"))(n_groups)
}

p_a <- ggplot(plot_df, aes(x = Axis.1, y = Axis.2, color = diet_group)) +
  geom_point() +
  stat_ellipse(aes(fill = diet_group), geom = "polygon", alpha = 0.15, linetype = 3) +
  scale_color_manual(values = pal) +
  scale_fill_manual(values = pal) +
  geom_point(
    data = medians,
    aes(x = Axis.1, y = Axis.2, fill = diet_group),
    size = 3, shape = 21, color = "black", stroke = 0.5, inherit.aes = FALSE
  ) +
  theme_minimal() +
  theme(
    panel.grid.major = element_blank(),
    panel.grid.minor = element_blank(),
    panel.background = element_blank(),
    axis.line.x = element_line(color = "black", size = 0.25),
    axis.line.y = element_line(color = "black", size = 0.25),
    axis.title.x = element_text(face = "bold", colour = "black", size = 12),
    axis.title.y = element_text(face = "bold", colour = "black", size = 12),
    axis.text.x = element_text(colour = "black", size = 10),
    axis.text.y = element_text(colour = "black", size = 10),
    axis.ticks = element_line(color = "black"),
    panel.border = element_blank()
  ) +
  labs(
    x = paste0("PCoA 1 (", 100 * round(pcoa_results$values$Relative_eig[1], 4), "%)"),
    y = paste0("PCoA 2 (", 100 * round(pcoa_results$values$Relative_eig[2], 4), "%)"),
    color = "Diet Group",
    fill = "Diet Group"
  )

# -------------------------
# Save
# -------------------------
ggsave(
  filename = out_fig_pcoa,
  plot = p_a,
  width = 5.1,
  height = 4.9,
  dpi = 300,
  units = "in"
)