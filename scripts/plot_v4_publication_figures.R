#!/usr/bin/env Rscript
# Make publication-readable views from saved Stage 3B v4 statistics only.
# This script does not fit or rerun the differential-expression model.
args <- commandArgs(trailingOnly = TRUE)
script_arg <- grep("^--file=", commandArgs(), value = TRUE)
if (!length(script_arg)) stop("Run with Rscript so the repository root can be located.")
root <- normalizePath(file.path(dirname(sub("^--file=", "", script_arg[[1L]])), ".."), winslash = "/")
out <- file.path(root, "results", "differential_expression_gene_biotype_v4")
out_arg <- if ("--output-dir" %in% args) args[[match("--output-dir", args) + 1L]] else out
if (identical(out_arg, "--output-dir") || is.na(out_arg)) stop("--output-dir requires a path.")
plot_out <- if (grepl("^(/|~)", out_arg)) path.expand(out_arg) else file.path(root, out_arg)
plot_out <- normalizePath(plot_out, winslash = "/", mustWork = FALSE)
if (!startsWith(plot_out, paste0(root, "/"))) stop("Output directory must remain inside the repository.")
pca_path <- file.path(out, "pca_scores.csv")
all_path <- file.path(out, "limma_gene_level_protein_coding_all_filtered.csv")
if (!file.exists(pca_path) || !file.exists(all_path)) stop("Saved v4 PCA scores or results are missing.")
pca <- read.csv(pca_path, check.names = FALSE)
res <- read.csv(all_path, check.names = FALSE)
if (nrow(pca) != 6L || !all(c("sample", "condition", "PC1", "PC2") %in% names(pca))) stop("Unexpected saved PCA input.")
if (nrow(res) != 11749L || !all(c("limma_log2_scale_contrast", "adjusted_p_value") %in% names(res))) stop("Unexpected saved v4 result input.")

dir.create(plot_out, recursive = TRUE, showWarnings = FALSE)
pca_file <- file.path(plot_out, "pca_readme.png")
volcano_file <- file.path(plot_out, "volcano_fdr_readme.png")
if (file.exists(pca_file) || file.exists(volcano_file)) stop("Refusing to overwrite an existing README figure.")
png(pca_file, width = 1600, height = 1200, res = 180)
par(mar = c(5.2, 5.2, 4.2, 1.2), cex.axis = 1.05, cex.lab = 1.15)
cols <- ifelse(pca$condition == "CFA", "firebrick3", "steelblue3")
xr <- range(pca$PC1); yr <- range(pca$PC2)
xpad <- diff(xr) * 0.16; ypad <- diff(yr) * 0.16
plot(pca$PC1, pca$PC2, xlim = xr + c(-xpad, xpad), ylim = yr + c(-ypad, ypad),
     col = cols, pch = 19, cex = 1.45,
     xlab = "PC1 (26.5% variance)", ylab = "PC2 (22.8% variance)",
     main = "PCA of log2(FPKM + 0.5), filtered M35 protein-coding genes")
label_pos <- c(CFA_1 = 3, CFA_2 = 3, CFA_3 = 1, Naive_1 = 3, Naive_2 = 2, Naive_3 = 1)
text(pca$PC1, pca$PC2, labels = pca$sample, pos = label_pos[pca$sample], offset = 0.75, cex = 1.0, xpd = NA)
legend("topright", legend = c("Naive", "CFA"), col = c("steelblue3", "firebrick3"), pch = 19, bty = "n", cex = 1.0)
dev.off()

q <- pmax(res$adjusted_p_value, .Machine$double.xmin)
y <- -log10(q)
sig <- res$adjusted_p_value < 0.05
cols <- ifelse(sig & res$limma_log2_scale_contrast > 0, "firebrick3",
               ifelse(sig & res$limma_log2_scale_contrast < 0, "steelblue3", "grey70"))
png(volcano_file, width = 1600, height = 1200, res = 180)
par(mar = c(5.2, 5.2, 4.2, 1.2), cex.axis = 1.05, cex.lab = 1.15)
plot(res$limma_log2_scale_contrast, y, col = cols, pch = 16, cex = 0.65,
     xlab = "Limma contrast: CFA minus Naive (log2 FPKM scale)",
     ylab = "-log10(BH-adjusted p-value)",
     main = "Stage 3B v4 differential-expression results")
abline(v = 0, lty = 2, col = "grey45")
abline(h = -log10(0.05), lty = 2, col = "grey45")
legend("topright", legend = c("FDR < 0.05, higher in CFA", "FDR < 0.05, lower in CFA", "FDR >= 0.05"),
       col = c("firebrick3", "steelblue3", "grey70"), pch = 16, bty = "n", cex = 0.9)
dev.off()
cat("Wrote", basename(pca_file), "and", basename(volcano_file), "from saved v4 tables.\n")
