#!/usr/bin/env Rscript

suppressPackageStartupMessages(library(limma))
args <- commandArgs(trailingOnly = TRUE)
script_arg <- grep("^--file=", commandArgs(), value = TRUE)
if (!length(script_arg)) stop("Run this file with Rscript so its repository root can be located.")
script_path <- normalizePath(sub("^--file=", "", script_arg[[1]]), winslash = "/")
repo_root <- normalizePath(file.path(dirname(script_path), ".."), winslash = "/")
output_flag <- match("--output-dir", args)
output_arg <- NULL
if (!is.na(output_flag)) {
  if (output_flag == length(args)) stop("--output-dir requires a path.")
  output_arg <- args[[output_flag + 1L]]
  args <- args[-c(output_flag, output_flag + 1L)]
}
project <- if (length(args)) normalizePath(args[[1]], winslash = "/") else repo_root
if (!identical(project, repo_root)) stop("Project root must be this script's repository root: ", repo_root)
input <- file.path(project, "data/raw/GSE283287_CFA-FPKM.csv.csv.gz")
outdir <- if (is.null(output_arg)) file.path(project, "results/exploratory_fpkm_limma") else {
  if (grepl("^(/|~)", output_arg)) path.expand(output_arg) else file.path(project, output_arg)
}
outdir <- normalizePath(outdir, winslash = "/", mustWork = FALSE)
if (outdir == project || !startsWith(outdir, paste0(project, "/"))) {
  stop("Output directory must be inside the repository: ", project)
}
if (dir.exists(outdir) && length(list.files(outdir, all.files = TRUE, no.. = TRUE))) {
  stop("Refusing to overwrite non-empty output directory: ", outdir,
       ". Choose a fresh in-repository path with --output-dir.")
}
dir.create(outdir, recursive = TRUE, showWarnings = FALSE)
stopifnot(file.exists(input))

samples <- data.frame(
  sample_id = c("GSM8659433", "GSM8659434", "GSM8659435", "GSM8659436", "GSM8659437", "GSM8659438"),
  sample = c("Naive_1", "Naive_2", "Naive_3", "CFA_1", "CFA_2", "CFA_3"),
  title = c("Naïve-rep 1", "Naïve-rep 2", "Naïve-rep 3", "CFA-rep 1", "CFA-rep 2", "CFA-rep 3"),
  condition = factor(c("Naive", "Naive", "Naive", "CFA", "CFA", "CFA"), levels = c("Naive", "CFA"))
)
write.csv(samples, file.path(outdir, "sample_metadata.csv"), row.names = FALSE)

d <- read.csv(gzfile(input), check.names = FALSE, stringsAsFactors = FALSE)
expr_cols <- c("FPKM.CFA_1", "FPKM.CFA_2", "FPKM.CFA_3", "FPKM.Naive_1", "FPKM.Naive_2", "FPKM.Naive_3")
stopifnot(all(c("gene_id", "gene_name", "trans_type", expr_cols) %in% names(d)))
if (anyDuplicated(d$gene_id)) stop("Duplicate gene IDs found; refusing implicit aggregation.")
raw <- as.matrix(d[, expr_cols]); storage.mode(raw) <- "numeric"
if (any(!is.finite(raw)) || any(raw < 0)) stop("Non-finite or negative FPKM values found.")
# Primary set is exactly annotated protein_coding; composite biotypes are excluded.
keep_pc <- d$trans_type == "protein_coding"
pc <- d[keep_pc, , drop = FALSE]
raw <- raw[keep_pc, , drop = FALSE]
colnames(raw) <- c("CFA_1", "CFA_2", "CFA_3", "Naive_1", "Naive_2", "Naive_3")
samples <- samples[match(colnames(raw), samples$sample), ]
rownames(samples) <- samples$sample
write.csv(samples, file.path(outdir, "sample_metadata.csv"), row.names = FALSE)

filtered <- rowSums(raw >= 1) >= 3
raw_f <- raw[filtered, , drop = FALSE]
logx <- log2(raw_f + 0.5)
design <- model.matrix(~0 + condition, data = samples)
colnames(design) <- c("Naive", "CFA")
fit <- lmFit(logx, design)
fit <- contrasts.fit(fit, makeContrasts(CFA_vs_Naive = CFA - Naive, levels = design))
fit <- eBayes(fit, trend = TRUE, robust = TRUE)
tt <- topTable(fit, coef = "CFA_vs_Naive", number = Inf, sort.by = "none", adjust.method = "BH")
se <- sqrt(fit$s2.post) * fit$stdev.unscaled[, "CFA_vs_Naive"]
means_cfa <- rowMeans(raw_f[, c("CFA_1", "CFA_2", "CFA_3"), drop = FALSE])
means_naive <- rowMeans(raw_f[, c("Naive_1", "Naive_2", "Naive_3"), drop = FALSE])
result <- data.frame(
  gene_id = pc$gene_id[filtered], gene_symbol = pc$gene_name[filtered], biotype = pc$trans_type[filtered],
  mean_CFA_FPKM = means_cfa, mean_Naive_FPKM = means_naive,
  descriptive_log2_fold_change = log2((means_cfa + 0.5) / (means_naive + 0.5)),
  limma_log2_scale_contrast = tt$logFC, standard_error = se, moderated_t = tt$t,
  p_value = tt$P.Value, adjusted_p_value = p.adjust(tt$P.Value, method = "BH"),
  stringsAsFactors = FALSE
)
result <- result[order(result$adjusted_p_value, result$p_value), ]
write.csv(result, file.path(outdir, "limma_fpkm_results_all_filtered_protein_coding.csv"), row.names = FALSE)

qc <- data.frame(sample = colnames(raw), condition = samples$condition,
  total_FPKM = colSums(raw), detected_FPKM_ge_1 = colSums(raw >= 1),
  median_FPKM = apply(raw, 2, median), mean_FPKM = colMeans(raw),
  median_log2_FPKM_plus_0.5 = apply(log2(raw + 0.5), 2, median),
  stringsAsFactors = FALSE)
write.csv(qc, file.path(outdir, "sample_qc_metrics.csv"), row.names = FALSE)
cor_mat <- cor(logx, method = "pearson")
write.csv(cor_mat, file.path(outdir, "sample_correlations.csv"))

pdf(file.path(outdir, "sample_expression_distributions.pdf"), width = 10, height = 6)
boxplot(as.data.frame(log2(raw + 0.5)), las = 2, ylab = "log2(FPKM + 0.5)", main = "Protein-coding sample expression")
dev.off()
pdf(file.path(outdir, "sample_correlation_heatmap.pdf"), width = 7, height = 6)
heatmap(cor_mat, symm = TRUE, main = "Pearson sample correlation (filtered genes)")
dev.off()
pca <- prcomp(t(logx), center = TRUE, scale. = FALSE)
pca_df <- data.frame(sample = rownames(pca$x), condition = samples[rownames(pca$x), "condition"], PC1 = pca$x[,1], PC2 = pca$x[,2])
write.csv(pca_df, file.path(outdir, "pca_scores.csv"), row.names = FALSE)
pdf(file.path(outdir, "pca.pdf"), width = 7, height = 6)
cols <- ifelse(pca_df$condition == "CFA", "firebrick", "steelblue")
plot(pca_df$PC1, pca_df$PC2, col = cols, pch = 19, xlab = sprintf("PC1 (%.1f%%)", 100*summary(pca)$importance[2,1]), ylab = sprintf("PC2 (%.1f%%)", 100*summary(pca)$importance[2,2]), main = "PCA of log2(FPKM + 0.5)")
text(pca_df$PC1, pca_df$PC2, labels = pca_df$sample, pos = 3, cex = .8)
legend("topright", legend = c("Naive", "CFA"), col = c("steelblue", "firebrick"), pch = 19)
dev.off()
pdf(file.path(outdir, "ma_plot.pdf"), width = 7, height = 6)
plotMA(fit, coef = "CFA_vs_Naive", main = "limma MA: CFA vs Naive")
abline(h = 0, col = "gray50", lty = 2)
dev.off()
pdf(file.path(outdir, "volcano_plot.pdf"), width = 7, height = 6)
with(result, plot(limma_log2_scale_contrast, -log10(pmax(p_value, .Machine$double.xmin)), pch = 16, cex = .45, col = ifelse(adjusted_p_value < .05, ifelse(limma_log2_scale_contrast > 0, "firebrick", "steelblue"), "gray65"), xlab = "Estimated contrast: log2(FPKM+0.5), CFA - Naive", ylab = "-log10(raw p-value", main = "Exploratory limma volcano"))
abline(v = 0, lty = 2)
dev.off()

sig <- result$adjusted_p_value < 0.05
up <- sum(sig & result$limma_log2_scale_contrast > 0)
down <- sum(sig & result$limma_log2_scale_contrast < 0)
writeLines(c(
  "Stage 3B: exploratory analysis of author-provided GSE283287 FPKM values.",
  "Input: data/raw/GSE283287_CFA-FPKM.csv.csv.gz; sample IDs and treatment titles verified against GEO family metadata.",
  "Only exact trans_type == protein_coding rows were used; duplicate gene IDs, missing/non-finite values and negative values were checked.",
  "Filter: FPKM >= 1 in at least 3 of 6 samples. Transform: log2(FPKM + 0.5). Model: limma linear model, CFA - Naive; eBayes(trend=TRUE, robust=TRUE); BH correction.",
  "Standard errors are derived from the moderated residual variance and contrast standard error (sqrt(s2.post) * stdev.unscaled).",
  sprintf("Protein-coding genes: %d; retained after filter: %d; FDR < 0.05: %d (higher CFA: %d; lower CFA: %d).", sum(keep_pc), sum(filtered), sum(sig), up, down),
  "This is exploratory analysis of author-provided FPKM, not count-based DESeq2/edgeR and not a reproduction or independent validation of the authors' statistical model.",
  "FPKM does not retain raw count sampling information. Three biological replicates per group limit statistical power. Bulk DRG and supplied processing/provenance further constrain interpretation.",
  "No samples were removed. PCA, correlations and QC metrics should be reviewed for unusual samples, including CFA_3 and Naive_3; visual separation alone is not a basis for exclusion.",
  "The Salmon transcriptome-only index is unrelated to this FPKM analysis and lacks decoy sequences; this exploratory analysis does not use it."
), file.path(outdir, "methods_and_results.txt"))
cat(sprintf("Genes tested: %d\nFDR < 0.05: %d (higher CFA %d; lower CFA %d)\n", nrow(result), sum(sig), up, down))
