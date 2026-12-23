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
out <- if (is.null(output_arg)) file.path(project, "results/exploratory_fpkm_limma_biotype_sensitivity") else {
  if (grepl("^(/|~)", output_arg)) path.expand(output_arg) else file.path(project, output_arg)
}
out <- normalizePath(out, winslash = "/", mustWork = FALSE)
if (out == project || !startsWith(out, paste0(project, "/"))) {
  stop("Output directory must be inside the repository: ", project)
}
if (dir.exists(out) && length(list.files(out, all.files = TRUE, no.. = TRUE))) {
  stop("Refusing to overwrite non-empty output directory: ", out,
       ". Choose a fresh in-repository path with --output-dir.")
}
dir.create(out, recursive = TRUE, showWarnings = FALSE)
d <- read.csv(gzfile(input), check.names = FALSE, stringsAsFactors = FALSE)
expr_cols <- c("FPKM.CFA_1","FPKM.CFA_2","FPKM.CFA_3","FPKM.Naive_1","FPKM.Naive_2","FPKM.Naive_3")
samples <- data.frame(sample=c("CFA_1","CFA_2","CFA_3","Naive_1","Naive_2","Naive_3"), condition=factor(c("CFA","CFA","CFA","Naive","Naive","Naive"),levels=c("Naive","CFA")))
design <- model.matrix(~0+condition,samples); colnames(design)<-c("Naive","CFA")
run_one <- function(label, keep) {
  x <- as.matrix(d[keep,expr_cols]); storage.mode(x)<-"numeric"
  if(any(!is.finite(x))||any(x<0)||anyDuplicated(d$gene_id[keep])) stop("Invalid selected input: ",label)
  rownames(x)<-d$gene_id[keep]; colnames(x)<-samples$sample
  passed <- rowSums(x>=1)>=3; xf<-log2(x[passed,,drop=FALSE]+0.5)
  fit<-lmFit(xf,design); fit<-contrasts.fit(fit,makeContrasts(CFA_vs_Naive=CFA-Naive,levels=design)); fit<-eBayes(fit,trend=TRUE,robust=TRUE)
  tt<-topTable(fit,coef="CFA_vs_Naive",number=Inf,sort.by="none",adjust.method="BH")
  z<-d[keep,,drop=FALSE][passed,,drop=FALSE]
  means_cfa<-rowMeans(x[passed,1:3,drop=FALSE]); means_naive<-rowMeans(x[passed,4:6,drop=FALSE])
  tab<-data.frame(gene_id=z$gene_id,gene_symbol=z$gene_name,biotype=z$trans_type,mean_CFA_FPKM=means_cfa,mean_Naive_FPKM=means_naive,descriptive_log2_fold_change=log2((means_cfa+.5)/(means_naive+.5)),limma_log2_scale_contrast=tt$logFC,standard_error=sqrt(fit$s2.post)*fit$stdev.unscaled[,1],moderated_t=tt$t,p_value=tt$P.Value,adjusted_p_value=p.adjust(tt$P.Value,"BH"))
  tab<-tab[order(tab$adjusted_p_value,tab$p_value),]
  write.csv(tab,file.path(out,paste0(label,"_complete_results.csv")),row.names=FALSE)
  sig<-tab$adjusted_p_value<.05
  list(tab=tab, n=sum(keep),filtered=sum(passed),sig=tab[sig,],up=sum(sig&tab$limma_log2_scale_contrast>0),down=sum(sig&tab$limma_log2_scale_contrast<0))
}
exact<-run_one("exact_protein_coding",d$trans_type=="protein_coding")
contains<-run_one("contains_protein_coding",grepl("(^|;)protein_coding($|;)",d$trans_type))
summary<-data.frame(policy=c("contains_protein_coding","exact_protein_coding"),genes_before_filter=c(contains$n,exact$n),genes_after_filter=c(contains$filtered,exact$filtered),FDR_below_0.05=c(nrow(contains$sig),nrow(exact$sig)),higher_CFA=c(contains$up,exact$up),lower_CFA=c(contains$down,exact$down))
write.csv(summary,file.path(out,"policy_summary.csv"),row.names=FALSE)
shared_test<-intersect(contains$tab$gene_id,exact$tab$gene_id); shared_sig<-intersect(contains$sig$gene_id,exact$sig$gene_id)
only_contains<-setdiff(contains$sig$gene_id,exact$sig$gene_id); only_exact<-setdiff(exact$sig$gene_id,contains$sig$gene_id)
both<-merge(contains$sig[,c("gene_id","gene_symbol","limma_log2_scale_contrast")],exact$sig[,c("gene_id","limma_log2_scale_contrast")],by="gene_id",suffixes=c("_contains","_exact"))
both$direction_agrees<-sign(both$limma_log2_scale_contrast_contains)==sign(both$limma_log2_scale_contrast_exact)
write.csv(both,file.path(out,"significant_under_both.csv"),row.names=FALSE)
write.csv(contains$sig[contains$sig$gene_id%in%only_contains,],file.path(out,"significant_contains_only.csv"),row.names=FALSE)
write.csv(exact$sig[exact$sig$gene_id%in%only_exact,],file.path(out,"significant_exact_only.csv"),row.names=FALSE)
writeLines(c(sprintf("Tested gene-set overlap: %d",length(shared_test)),sprintf("Significant-set overlap: %d",length(shared_sig)),sprintf("Significant only contains: %d",length(only_contains)),sprintf("Significant only exact: %d",length(only_exact)),sprintf("Shared significant genes with agreeing direction: %d/%d",sum(both$direction_agrees),nrow(both))),file.path(out,"comparison_summary.txt"))
