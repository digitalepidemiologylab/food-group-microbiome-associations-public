# R packages used for the paper (R 4.5.2). Versions used are noted next to each package.
#   Rscript install_r_packages.R

cran <- c(
  "mgcv",          # 1.9.4  (GAM, exploratory)
  "vegan",         # 2.7.2  (PCoA, Figure 5c)
  "dplyr",         # 1.2.0
  "ggplot2",       # 4.0.2
  "patchwork",     # 1.3.2
  "RColorBrewer"   # 1.1.3
)
install.packages(setdiff(cran, rownames(installed.packages())))

if (!requireNamespace("BiocManager", quietly = TRUE)) install.packages("BiocManager")
BiocManager::install(c(
  "DirichletMultinomial",  # 1.52.0 (DMM dietary profiles, Figure 5)
  "maaslin3"               # 1.2.0  (PICRUSt2 pathway associations, Figure 4)
))
# lattice and parallel ship with R.
