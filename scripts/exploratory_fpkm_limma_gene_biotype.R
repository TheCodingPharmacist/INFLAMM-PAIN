#!/usr/bin/env Rscript
suppressPackageStartupMessages(library(limma))

args <- commandArgs(trailingOnly = TRUE)
get_arg <- function(flag, default = NULL) {
  i <- match(flag, args)
  if (is.na(i)) return(default)
  if (i == length(args)) stop(flag, " requires a value")
  args[[i + 1L]]
}
script_arg <- grep("^--file=", commandArgs(), value = TRUE)
if (!length(script_arg)) stop("Run with Rscript so the repository root can be located.")
script_path <- normalizePath(sub("^--file=", "", script_arg[[1L]]), winslash = "/")
repo_root <- normalizePath(file.path(dirname(script_path), ".."), winslash = "/")
project <- get_arg("--project-root", repo_root)
project <- normalizePath(project, winslash = "/")
if (!identical(project, repo_root)) stop("Project root must match this script's repository root: ", repo_root)
annotation <- get_arg("--annotation-gtf")
if (is.null(annotation) || !nzchar(annotation)) {
  stop("Required input missing: pass --annotation-gtf with the GENCODE mouse M35 primary-assembly GTF. See data/README.md for source and checksum.")
}
annotation <- normalizePath(annotation, winslash = "/")
out_arg <- get_arg("--output-dir", "results/differential_expression_gene_biotype_v4")
outdir <- if (grepl("^(/|~)", out_arg)) path.expand(out_arg) else file.path(project, out_arg)
outdir <- normalizePath(outdir, winslash = "/", mustWork = FALSE)
if (outdir == project || !startsWith(outdir, paste0(project, "/"))) stop("Output directory must remain inside the repository.")
if (dir.exists(outdir) && length(list.files(outdir, all.files = TRUE, no.. = TRUE))) {
  stop("Refusing to overwrite non-empty output directory: ", outdir)
}
dir.create(outdir, recursive = TRUE, showWarnings = FALSE)

input <- file.path(project, "data/raw/GSE283287_CFA-FPKM.csv.csv.gz")
map_path <- file.path(project, "results/gene_biotype_review_v1/gene_level_biotype_mapping.csv")
exact_path <- file.path(project, "results/exploratory_fpkm_limma_biotype_sensitivity/exact_protein_coding_complete_results.csv")
broad_path <- file.path(project, "results/exploratory_fpkm_limma_biotype_sensitivity/contains_protein_coding_complete_results.csv")
shortlist_path <- file.path(project, "results/tables/working_shortlist_25.csv")
for (p in c(input, map_path, exact_path, broad_path, shortlist_path, annotation)) if (!file.exists(p)) stop("Missing required input: ", p)

sha256 <- function(path) {
  out <- suppressWarnings(system2("shasum", c("-a", "256", shQuote(path)), stdout = TRUE, stderr = FALSE))
  if (length(out) && !is.null(attr(out, "status")) && attr(out, "status") != 0L) out <- character()
  if (!length(out)) out <- suppressWarnings(system2("sha256sum", shQuote(path), stdout = TRUE, stderr = FALSE))
  if (!length(out)) stop("Could not calculate SHA-256 for annotation GTF.")
  strsplit(out[[1L]], "[[:space:]]+")[[1L]][1L]
}
annotation_sha256 <- sha256(annotation)

# Parse only GTF gene features. Biotype is read from gene_type, never inferred from transcripts.
extract_gtf_attr <- function(s, key) {
  m <- regexec(paste0("(?:^|;)[[:space:]]*", key, ' "([^"]+)"'), s, perl = TRUE)
  z <- regmatches(s, m)[[1L]]
  if (length(z) < 2L) NA_character_ else z[2L]
}
con <- gzfile(annotation, open = "rt")
gtf_genes <- list(); k <- 0L
repeat {
  block <- readLines(con, n = 100000L, warn = FALSE)
  if (!length(block)) break
  block <- block[grepl("\\tgene\\t", block)]
  if (!length(block)) next
  for (line in block) {
    f <- strsplit(line, "\\t", fixed = FALSE)[[1L]]
    if (length(f) != 9L) stop("Malformed GTF gene feature encountered.")
    gid <- sub("\\..*$", "", extract_gtf_attr(f[9L], "gene_id"))
    gname <- extract_gtf_attr(f[9L], "gene_name")
    gtype <- extract_gtf_attr(f[9L], "gene_type")
    if (is.na(gid) || is.na(gtype)) stop("GTF gene feature lacks gene_id or gene_type.")
    k <- k + 1L
    gtf_genes[[k]] <- c(gene_id = gid, gene_name = gname, gene_type = gtype)
  }
}
close(con)
gtf_genes <- as.data.frame(do.call(rbind, gtf_genes), stringsAsFactors = FALSE)
if (anyDuplicated(gtf_genes$gene_id)) stop("GTF has duplicate gene IDs; refusing ambiguous annotation.")

mapping <- read.csv(map_path, check.names = FALSE, stringsAsFactors = FALSE)
source <- read.csv(gzfile(input), check.names = FALSE, stringsAsFactors = FALSE)
expr_cols <- c("FPKM.CFA_1", "FPKM.CFA_2", "FPKM.CFA_3", "FPKM.Naive_1", "FPKM.Naive_2", "FPKM.Naive_3")
required <- c("gene_id", "gene_name", "trans_type", expr_cols)
if (!all(required %in% names(source))) stop("Source table missing required columns.")
if (nrow(source) != 55401L || length(unique(source$gene_id)) != 55401L) stop("Source gene count/uniqueness differs from the audited 55,401.")
if (anyDuplicated(mapping$ensembl_gene_id)) stop("Mapping audit contains duplicate Ensembl gene IDs.")
if (nrow(mapping) != 55401L || length(unique(mapping$ensembl_gene_id)) != 55401L) stop("Mapping row count or ID uniqueness differs from audited input.")
if (!identical(source$gene_id, mapping$ensembl_gene_id)) stop("Mapping rows do not correspond one-to-one and in order to source IDs.")
if (sum(mapping$mapping_status == "mapped_gene_id") != 52135L || sum(mapping$mapping_status == "unmapped_gene_id") != 3266L) stop("Mapping coverage differs from approved audit counts.")
if (sum(mapping$symbol_agreement == "agree") != 49560L || sum(mapping$symbol_agreement == "disagree") != 2575L) stop("Symbol agreement counts differ from approved audit counts.")
if (sum(mapping$reference_gene_biotype == "protein_coding") != 21582L) stop("M35 gene-level protein-coding count differs from approved audit.")
# Re-validate the audit against the GTF itself by gene ID, including unmapped status.
gtf_ix <- match(mapping$ensembl_gene_id, gtf_genes$gene_id)
if (!identical(!is.na(gtf_ix), mapping$mapping_status == "mapped_gene_id")) stop("Mapping status does not agree with parsed GTF gene features.")
valid_mapped <- !is.na(gtf_ix)
if (any(mapping$reference_gene_biotype[valid_mapped] != gtf_genes$gene_type[gtf_ix[valid_mapped]])) stop("Mapping biotypes do not agree with parsed GTF gene_type values.")
ref_symbols <- gtf_genes$gene_name[gtf_ix[valid_mapped]]
ref_symbols[is.na(ref_symbols)] <- ""
if (any(mapping$reference_gene_symbol[valid_mapped] != ref_symbols)) stop("Mapping symbols do not agree with parsed GTF gene_name values.")
if (sum(mapping$reference_gene_biotype == "protein_coding" & source$trans_type == "protein_coding") != 8231L) stop("Exact-policy overlap differs from approved audit.")
source_broad <- vapply(strsplit(source$trans_type, ";", fixed = TRUE), function(z) "protein_coding" %in% trimws(z), logical(1))
if (sum(mapping$reference_gene_biotype == "protein_coding" & source_broad) != 21421L) stop("Broader-policy overlap differs from approved audit.")

samples <- data.frame(
  sample_id = c("GSM8659436", "GSM8659437", "GSM8659438", "GSM8659433", "GSM8659434", "GSM8659435"),
  sample = c("CFA_1", "CFA_2", "CFA_3", "Naive_1", "Naive_2", "Naive_3"),
  GEO_title = c("CFA-rep 1", "CFA-rep 2", "CFA-rep 3", "Naïve-rep 1", "Naïve-rep 2", "Naïve-rep 3"),
  condition = factor(c("CFA", "CFA", "CFA", "Naive", "Naive", "Naive"), levels = c("Naive", "CFA")),
  expression_column = expr_cols,
  stringsAsFactors = FALSE
)
raw_all <- as.matrix(source[, expr_cols]); storage.mode(raw_all) <- "numeric"
if (any(!is.finite(raw_all)) || any(raw_all < 0)) stop("Source contains non-finite or negative FPKM values.")
colnames(raw_all) <- samples$sample
rownames(raw_all) <- source$gene_id
pc <- mapping$reference_gene_biotype == "protein_coding"
if (sum(pc) != 21582L) stop("Incorrect M35 primary gene set size.")
raw <- raw_all[pc, , drop = FALSE]
source_pc <- source[pc, , drop = FALSE]
filtered <- rowSums(raw >= 1) >= 3L
raw_f <- raw[filtered, , drop = FALSE]
source_f <- source_pc[filtered, , drop = FALSE]
logx <- log2(raw_f + 0.5)
rownames(logx) <- source_f$gene_id
if (ncol(logx) != 6L || nrow(logx) == 0L) stop("Unexpected analysis matrix dimensions.")

# Fixed model and contrast: three CFA and three Naive biological replicates; CFA minus Naive.
rownames(samples) <- samples$sample
design <- model.matrix(~0 + condition, data = samples)
colnames(design) <- c("Naive", "CFA")
if (!identical(rownames(design), samples$sample) || !identical(as.character(samples$condition), c("CFA", "CFA", "CFA", "Naive", "Naive", "Naive"))) stop("Sample design/order validation failed.")
contrast <- makeContrasts(CFA_vs_Naive = CFA - Naive, levels = design)
fit <- lmFit(logx, design)
fit <- contrasts.fit(fit, contrast)
fit <- eBayes(fit, trend = TRUE, robust = TRUE)
tt <- topTable(fit, coef = "CFA_vs_Naive", number = Inf, sort.by = "none", adjust.method = "BH")
se <- sqrt(fit$s2.post) * fit$stdev.unscaled[, "CFA_vs_Naive"]
padj <- p.adjust(tt$P.Value, method = "BH")
mean_cfa <- rowMeans(raw_f[, 1:3, drop = FALSE])
mean_naive <- rowMeans(raw_f[, 4:6, drop = FALSE])
result <- data.frame(
  gene_id = source_f$gene_id,
  gene_symbol = source_f$gene_name,
  reference_gene_symbol = mapping$reference_gene_symbol[match(source_f$gene_id, mapping$ensembl_gene_id)],
  gene_biotype = mapping$reference_gene_biotype[match(source_f$gene_id, mapping$ensembl_gene_id)],
  mean_CFA_FPKM = mean_cfa, mean_Naive_FPKM = mean_naive,
  descriptive_log2_fold_change = log2((mean_cfa + 0.5) / (mean_naive + 0.5)),
  limma_log2_scale_contrast = tt$logFC, standard_error = se,
  moderated_t = tt$t, p_value = tt$P.Value, adjusted_p_value = padj,
  abs_effect_ge_0.5 = abs(tt$logFC) >= 0.5,
  CFA_1_FPKM = raw_f[, "CFA_1"], CFA_2_FPKM = raw_f[, "CFA_2"], CFA_3_FPKM = raw_f[, "CFA_3"],
  Naive_1_FPKM = raw_f[, "Naive_1"], Naive_2_FPKM = raw_f[, "Naive_2"], Naive_3_FPKM = raw_f[, "Naive_3"],
  stringsAsFactors = FALSE
)
if (anyDuplicated(result$gene_id)) stop("Duplicate result IDs.")
if (any(!is.finite(result$p_value)) || any(!is.finite(result$adjusted_p_value)) || any(!is.finite(result$limma_log2_scale_contrast)) || any(!is.finite(result$standard_error))) stop("Non-finite inferential result.")
if (max(abs(result$adjusted_p_value - p.adjust(result$p_value, "BH"))) > 1e-14) stop("BH validation failed.")
result <- result[order(result$adjusted_p_value, result$p_value, result$gene_id), ]
rownames(result) <- NULL
sig <- result[result$adjusted_p_value < 0.05, , drop = FALSE]
sig <- sig[order(sig$adjusted_p_value, sig$p_value), , drop = FALSE]
write.csv(result, file.path(outdir, "limma_gene_level_protein_coding_all_filtered.csv"), row.names = FALSE)
write.csv(sig, file.path(outdir, "limma_gene_level_protein_coding_significant_fdr_0.05.csv"), row.names = FALSE)
write.csv(samples, file.path(outdir, "sample_metadata.csv"), row.names = FALSE)

# QC on this analysis's filtered gene set.
cor_mat <- cor(logx, method = "pearson")
write.csv(cor_mat, file.path(outdir, "sample_correlation_matrix.csv"))
cor_long <- as.data.frame(as.table(cor_mat), stringsAsFactors = FALSE)
names(cor_long) <- c("sample_1", "sample_2", "pearson_correlation")
write.csv(cor_long, file.path(outdir, "sample_correlation_table.csv"), row.names = FALSE)
within <- cor_mat[1:3, 1:3][upper.tri(cor_mat[1:3, 1:3])]
between <- as.vector(cor_mat[1:3, 4:6])
qc <- data.frame(sample = samples$sample, condition = samples$condition,
  detected_FPKM_ge_1_gene_level_PC = colSums(raw >= 1),
  total_FPKM_gene_level_PC = colSums(raw), mean_FPKM_gene_level_PC = colMeans(raw),
  median_FPKM_gene_level_PC = apply(raw, 2, median),
  median_log2_FPKM_plus_0.5_gene_level_PC = apply(log2(raw + 0.5), 2, median),
  mean_log2_FPKM_plus_0.5_filtered = colMeans(logx),
  correlation_within_group_mean = ifelse(samples$condition == "CFA", mean(cor_mat[1:3, 1:3][upper.tri(cor_mat[1:3, 1:3])]), mean(cor_mat[4:6, 4:6][upper.tri(cor_mat[4:6, 4:6])])),
  stringsAsFactors = FALSE)
write.csv(qc, file.path(outdir, "sample_qc_metrics.csv"), row.names = FALSE)
cor_summary <- data.frame(comparison = c("within_CFA", "within_Naive", "between_CFA_Naive"),
  n_correlations = c(3L, 3L, 9L),
  mean_pearson_r = c(mean(cor_mat[1:3, 1:3][upper.tri(cor_mat[1:3, 1:3])]), mean(cor_mat[4:6, 4:6][upper.tri(cor_mat[4:6, 4:6])]), mean(between)),
  min_pearson_r = c(min(cor_mat[1:3, 1:3][upper.tri(cor_mat[1:3, 1:3])]), min(cor_mat[4:6, 4:6][upper.tri(cor_mat[4:6, 4:6])]), min(between)),
  max_pearson_r = c(max(cor_mat[1:3, 1:3][upper.tri(cor_mat[1:3, 1:3])]), max(cor_mat[4:6, 4:6][upper.tri(cor_mat[4:6, 4:6])]), max(between)))
write.csv(cor_summary, file.path(outdir, "correlation_group_summary.csv"), row.names = FALSE)

pca <- prcomp(t(logx), center = TRUE, scale. = FALSE)
pca_scores <- data.frame(sample = rownames(pca$x), condition = samples$condition[match(rownames(pca$x), samples$sample)], PC1 = pca$x[, 1L], PC2 = pca$x[, 2L], stringsAsFactors = FALSE)
pca_var <- (pca$sdev^2) / sum(pca$sdev^2)
pca_summary <- data.frame(component = paste0("PC", seq_along(pca_var)), standard_deviation = pca$sdev, variance_proportion = pca_var, variance_percent = 100 * pca_var)
write.csv(pca_scores, file.path(outdir, "pca_scores.csv"), row.names = FALSE)
write.csv(pca_summary, file.path(outdir, "pca_variance_summary.csv"), row.names = FALSE)
pc1_cfa <- pca_scores$PC1[pca_scores$condition == "CFA"]
pc1_naive <- pca_scores$PC1[pca_scores$condition == "Naive"]
pc1_overlap <- max(min(pc1_cfa), min(pc1_naive)) <= min(max(pc1_cfa), max(pc1_naive))

plot_distribution <- function(file, device) {
  device(file, width = 10, height = 6, res = if (identical(device, png)) 160 else NA)
  boxplot(as.data.frame(log2(raw + 0.5)), las = 2, ylab = "log2(FPKM + 0.5)", main = "M35 gene-level protein-coding expression", col = rep(c("firebrick", "steelblue"), each = 3))
  dev.off()
}
# Base graphics only, to avoid adding package dependencies.
pdf(file.path(outdir, "sample_expression_distributions.pdf"), width = 10, height = 6)
boxplot(as.data.frame(log2(raw + 0.5)), las = 2, ylab = "log2(FPKM + 0.5)", main = "M35 gene-level protein-coding expression", col = rep(c("firebrick", "steelblue"), each = 3)); dev.off()
png(file.path(outdir, "sample_expression_distributions.png"), width = 1600, height = 960, res = 160)
boxplot(as.data.frame(log2(raw + 0.5)), las = 2, ylab = "log2(FPKM + 0.5)", main = "M35 gene-level protein-coding expression", col = rep(c("firebrick", "steelblue"), each = 3)); dev.off()
pdf(file.path(outdir, "sample_correlation_heatmap.pdf"), width = 7, height = 6); heatmap(cor_mat, Rowv = NA, Colv = NA, scale = "none", symm = TRUE, main = "Pearson correlations: filtered genes"); dev.off()
png(file.path(outdir, "sample_correlation_heatmap.png"), width = 1120, height = 960, res = 160); heatmap(cor_mat, Rowv = NA, Colv = NA, scale = "none", symm = TRUE, main = "Pearson correlations: filtered genes"); dev.off()
plot_pca <- function() {
  cols <- ifelse(pca_scores$condition == "CFA", "firebrick", "steelblue")
  plot(pca_scores$PC1, pca_scores$PC2, col = cols, pch = 19, xlab = sprintf("PC1 (%.1f%%)", 100 * pca_var[1L]), ylab = sprintf("PC2 (%.1f%%)", 100 * pca_var[2L]), main = "PCA: log2(FPKM + 0.5), filtered M35 protein-coding genes")
  text(pca_scores$PC1, pca_scores$PC2, labels = pca_scores$sample, pos = 3, cex = .85)
  legend("topright", legend = c("Naive", "CFA"), col = c("steelblue", "firebrick"), pch = 19)
}
pdf(file.path(outdir, "pca.pdf"), width = 7, height = 6); plot_pca(); dev.off()
png(file.path(outdir, "pca.png"), width = 1120, height = 960, res = 160); plot_pca(); dev.off()
pdf(file.path(outdir, "ma_plot.pdf"), width = 7, height = 6); plotMA(fit, coef = "CFA_vs_Naive", main = "limma MA: CFA minus Naive"); abline(h = 0, col = "gray50", lty = 2); dev.off()
png(file.path(outdir, "ma_plot.png"), width = 1120, height = 960, res = 160); plotMA(fit, coef = "CFA_vs_Naive", main = "limma MA: CFA minus Naive"); abline(h = 0, col = "gray50", lty = 2); dev.off()
plot_volcano <- function() {
  with(result, plot(limma_log2_scale_contrast, -log10(pmax(p_value, .Machine$double.xmin)), pch = 16, cex = .45,
    col = ifelse(adjusted_p_value < .05, ifelse(limma_log2_scale_contrast > 0, "firebrick", "steelblue"), "gray65"),
    xlab = "Estimated contrast: log2(FPKM + 0.5), CFA - Naive", ylab = "-log10(raw p-value)", main = "Exploratory limma volcano"))
  abline(v = 0, lty = 2); abline(h = -log10(.05), col = "gray50", lty = 2)
}
pdf(file.path(outdir, "volcano_plot.pdf"), width = 7, height = 6); plot_volcano(); dev.off()
png(file.path(outdir, "volcano_plot.png"), width = 1120, height = 960, res = 160); plot_volcano(); dev.off()

# Reconstruct old policy eligibility/filter counts from the same source; use accepted saved outputs for old FDR values.
exact_keep <- source$trans_type == "protein_coding"
broad_keep <- source_broad
policy_summary <- data.frame(
  policy = c("M35 gene-level protein_coding", "exact transcript-label protein_coding", "contains transcript-label protein_coding"),
  genes_before_filter = c(sum(pc), sum(exact_keep), sum(broad_keep)),
  genes_after_filter = c(sum(rowSums(raw >= 1) >= 3L), sum(rowSums(raw_all[exact_keep, , drop = FALSE] >= 1) >= 3L), sum(rowSums(raw_all[broad_keep, , drop = FALSE] >= 1) >= 3L)),
  significant_FDR_lt_0.05 = c(nrow(sig), NA_integer_, NA_integer_),
  higher_CFA = c(sum(sig$limma_log2_scale_contrast > 0), NA_integer_, NA_integer_),
  lower_CFA = c(sum(sig$limma_log2_scale_contrast < 0), NA_integer_, NA_integer_),
  stringsAsFactors = FALSE)
old_exact <- read.csv(exact_path, stringsAsFactors = FALSE)
old_broad <- read.csv(broad_path, stringsAsFactors = FALSE)
old_exact <- old_exact[!duplicated(old_exact$gene_id), ]; old_broad <- old_broad[!duplicated(old_broad$gene_id), ]
for (j in 2:3) {
  old <- if (j == 2L) old_exact else old_broad
  policy_summary$significant_FDR_lt_0.05[j] <- sum(old$adjusted_p_value < 0.05)
  policy_summary$higher_CFA[j] <- sum(old$adjusted_p_value < 0.05 & old$limma_log2_scale_contrast > 0)
  policy_summary$lower_CFA[j] <- sum(old$adjusted_p_value < 0.05 & old$limma_log2_scale_contrast < 0)
}
write.csv(policy_summary, file.path(outdir, "annotation_policy_comparison.csv"), row.names = FALSE)

compare_sig <- function(old, old_name) {
  os <- old[old$adjusted_p_value < .05, , drop = FALSE]
  ns <- sig
  ids <- intersect(os$gene_id, ns$gene_id)
  oi <- match(ids, os$gene_id); ni <- match(ids, ns$gene_id)
  direction_ok <- sign(os$limma_log2_scale_contrast[oi]) == sign(ns$limma_log2_scale_contrast[ni])
  data.frame(comparison = old_name, earlier_significant = nrow(os), new_significant = nrow(ns), overlap = length(ids),
    earlier_only = length(setdiff(os$gene_id, ns$gene_id)), new_only = length(setdiff(ns$gene_id, os$gene_id)),
    shared_direction_agreement = sum(direction_ok), shared_direction_total = length(ids), stringsAsFactors = FALSE)
}
sig_overlap <- rbind(compare_sig(old_exact, "M35 vs exact policy"), compare_sig(old_broad, "M35 vs contains policy"))
write.csv(sig_overlap, file.path(outdir, "significant_set_overlap_direction.csv"), row.names = FALSE)

# Per-gene FDR comparison for the union of genes significant in either previous policy.
prior_sig_ids <- unique(c(old_exact$gene_id[old_exact$adjusted_p_value < .05], old_broad$gene_id[old_broad$adjusted_p_value < .05]))
new_ix <- match(prior_sig_ids, result$gene_id)
fdr_changes <- data.frame(gene_id = prior_sig_ids,
  exact_policy_FDR = old_exact$adjusted_p_value[match(prior_sig_ids, old_exact$gene_id)],
  contains_policy_FDR = old_broad$adjusted_p_value[match(prior_sig_ids, old_broad$gene_id)],
  M35_gene_level_FDR = result$adjusted_p_value[new_ix],
  M35_gene_level_contrast = result$limma_log2_scale_contrast[new_ix],
  M35_abs_effect_ge_0.5 = result$abs_effect_ge_0.5[new_ix],
  M35_status = ifelse(is.na(new_ix), "not retained after gene-level expression filter", "tested"),
  stringsAsFactors = FALSE)
write.csv(fdr_changes, file.path(outdir, "prior_significant_gene_fdr_comparison.csv"), row.names = FALSE)
shared8_ids <- intersect(old_exact$gene_id[old_exact$adjusted_p_value < .05], old_broad$gene_id[old_broad$adjusted_p_value < .05])
shared8_ix <- match(shared8_ids, result$gene_id)
shared8 <- data.frame(gene_id = shared8_ids,
  gene_symbol = result$gene_symbol[shared8_ix],
  exact_policy_FDR = old_exact$adjusted_p_value[match(shared8_ids, old_exact$gene_id)],
  contains_policy_FDR = old_broad$adjusted_p_value[match(shared8_ids, old_broad$gene_id)],
  M35_gene_level_FDR = result$adjusted_p_value[shared8_ix],
  M35_contrast_CFA_minus_Naive = result$limma_log2_scale_contrast[shared8_ix],
  M35_status = ifelse(result$adjusted_p_value[shared8_ix] < .05, "FDR < 0.05", "not FDR significant"),
  stringsAsFactors = FALSE)
write.csv(shared8, file.path(outdir, "shared_8_previous_significant_status.csv"), row.names = FALSE)

# Historical original 25 candidates: annotate current statistics by ID without promoting or editing the shortlist.
shortlist <- read.csv(shortlist_path, check.names = FALSE, stringsAsFactors = FALSE)
if (!"gene_id" %in% names(shortlist)) stop("Historical 25-candidate list lacks gene_id.")
short_ix <- match(shortlist$gene_id, result$gene_id)
short_map_ix <- match(shortlist$gene_id, mapping$ensembl_gene_id)
short_status <- data.frame(gene_id = shortlist$gene_id, historical_symbol = shortlist$gene_name,
  M35_reference_symbol = mapping$reference_gene_symbol[short_map_ix], M35_gene_biotype = mapping$reference_gene_biotype[short_map_ix],
  tested_in_M35_analysis = !is.na(short_ix), M35_FDR = result$adjusted_p_value[short_ix],
  M35_contrast_CFA_minus_Naive = result$limma_log2_scale_contrast[short_ix],
  M35_abs_effect_ge_0.5 = result$abs_effect_ge_0.5[short_ix],
  M35_status = ifelse(is.na(short_map_ix) | mapping$mapping_status[short_map_ix] != "mapped_gene_id", "unmapped", ifelse(is.na(short_ix), "not retained after expression filter", ifelse(result$adjusted_p_value[short_ix] < .05, "FDR < 0.05", "not FDR significant"))),
  stringsAsFactors = FALSE)
write.csv(short_status, file.path(outdir, "historical_25_candidate_status.csv"), row.names = FALSE)

unmapped <- mapping[mapping$mapping_status == "unmapped_gene_id", c("ensembl_gene_id", "geo_gene_symbol", "trans_type", "mapping_status", "symbol_agreement", "reference_release")]
write.csv(unmapped, file.path(outdir, "unmapped_gene_ids_unclassified.csv"), row.names = FALSE)

# Build a validation report from computed objects.
fdr_n <- sum(result$adjusted_p_value < .05)
up_n <- sum(result$adjusted_p_value < .05 & result$limma_log2_scale_contrast > 0)
down_n <- sum(result$adjusted_p_value < .05 & result$limma_log2_scale_contrast < 0)
validation_lines <- c(
  "Software validation report (not biological validation)",
  paste("Source gene rows:", nrow(source)), paste("Unique source gene IDs:", length(unique(source$gene_id))),
  paste("Mapping rows / unique IDs:", nrow(mapping), "/", length(unique(mapping$ensembl_gene_id))),
  paste("Mapped / unmapped IDs:", sum(valid_mapped), "/", sum(!valid_mapped)),
  paste("GTF gene features:", nrow(gtf_genes)), paste("M35 protein-coding source IDs:", sum(pc)),
  paste("Exact / broad overlap with M35 protein-coding:", sum(pc & exact_keep), "/", sum(pc & broad_keep)),
  paste("Retained after FPKM >= 1 in >= 3 of 6:", nrow(result)),
  paste("Tested unique IDs:", length(unique(result$gene_id))), paste("FDR < 0.05:", fdr_n), paste("Higher CFA / lower CFA:", up_n, "/", down_n),
  paste("Non-finite p-values / contrasts:", sum(!is.finite(result$p_value)), "/", sum(!is.finite(result$limma_log2_scale_contrast))),
  paste("Duplicated result IDs:", anyDuplicated(result$gene_id)),
  paste("BH adjusted values match p.adjust:", max(abs(result$adjusted_p_value - p.adjust(result$p_value, "BH"))) <= 1e-14),
  paste("Contrast:", "CFA minus Naive"), paste("Expression transform:", "log2(FPKM + 0.5)"),
  paste("Sample assignment:", paste(paste(samples$sample, samples$condition, sep = "="), collapse = "; ")),
  paste("Annotation GTF SHA-256:", annotation_sha256),
  paste("Unmapped IDs retained as unclassified:", nrow(unmapped)),
  paste("Symbol disagreements retained by ID:", sum(mapping$symbol_agreement == "disagree")),
  "All automated software checks passed. This does not validate the biological conclusions or author-provided FPKM values."
)
writeLines(validation_lines, file.path(outdir, "validation_report.txt"))

pc1_text <- if (pc1_overlap) "PC1 score ranges overlap between conditions; PC1 does not cleanly separate CFA and Naive." else "PC1 score ranges do not overlap between conditions in these six samples; this is descriptive and not evidence of validated classification."
methods <- c(
  "Exploratory gene-level protein-coding analysis of author-provided GSE283287 FPKM values.",
  paste("Input:", "data/raw/GSE283287_CFA-FPKM.csv.csv.gz"),
  paste("Annotation source:", basename(annotation)), "Reference: GENCODE mouse M35, primary assembly, GRCm39 / Ensembl 112; gene feature gene_type; selected with gene_type == protein_coding.",
  "M35 was selected to match the project's fixed GENCODE M35/GRCm39 reference, not as a reconstruction of the original GEO annotation release.",
  paste("Annotation retrieval date:", "2026-12-23"), paste("Annotation SHA-256:", annotation_sha256),
  "Mapping was by Ensembl gene ID only. Unmapped IDs remain unclassified; symbol mismatches were retained and reported.",
  "Samples: three CFA and three Naive biological replicates, all retained. Filter: FPKM >= 1 in at least 3 of 6 samples. Transformation: log2(FPKM + 0.5).",
  "Model: limma linear model with CFA minus Naive contrast; eBayes(trend=TRUE, robust=TRUE); BH adjustment over the complete tested set. Significance remains FDR < 0.05.",
  "abs_effect_ge_0.5 is an informational flag and does not change statistical significance.",
  sprintf("Genes before filtering: %d; after filtering: %d; FDR < 0.05: %d (higher CFA %d; lower CFA %d).", sum(pc), nrow(result), fdr_n, up_n, down_n),
  sprintf("PC1 explains %.2f%%; %s", 100 * pca_var[1L], pc1_text),
  sprintf("Mean within-CFA correlation: %.4f; within-Naive: %.4f; between-group: %.4f.", cor_summary$mean_pearson_r[1L], cor_summary$mean_pearson_r[2L], cor_summary$mean_pearson_r[3L]),
  sprintf("Absolute contrast median %.4f; IQR %.4f to %.4f; genes with |contrast| >= 0.5: %d/%d.", median(abs(result$limma_log2_scale_contrast)), quantile(abs(result$limma_log2_scale_contrast), .25), quantile(abs(result$limma_log2_scale_contrast), .75), sum(result$abs_effect_ge_0.5), nrow(result)),
  "This is exploratory FPKM analysis, not count-based DESeq2/edgeR and not an independent reproduction of the authors' model. FPKM does not preserve raw count sampling information; three replicates per group limit power. No sample was excluded based on PCA.",
  "Existing exact and contains transcript-label results are preserved as sensitivity analyses. The new tested universe changes BH correction, so previous significance is not assumed to persist.",
  "Fabp7 and Nppb retain provisional status. No candidate tiers were regenerated. The original 25-candidate shortlist is reported as historical only; literature grades were not revalidated here."
)
writeLines(methods, file.path(outdir, "methods_and_results_report.txt"))

cat(sprintf("Output: %s\nGenes before filter: %d\nGenes after filter: %d\nFDR < 0.05: %d (higher CFA %d; lower CFA %d)\nPC1 variance: %.2f%%; ranges overlap: %s\nGTF SHA-256: %s\n",
  outdir, sum(pc), nrow(result), fdr_n, up_n, down_n, 100 * pca_var[1L], pc1_overlap, annotation_sha256))
