# INFLAMM-PAIN

## Weekly Research Report \| Week 1

**Project:** Bioinformatics investigation of molecular mechanisms
associated with inflammatory pain\
**Dataset:** GSE283287 \| NCBI Gene Expression Omnibus\
**Organism:** *Mus musculus*\
**Tissue:** Dorsal root ganglion (DRG)\
**Comparison:** CFA-induced inflammatory pain versus naïve control

## 1. Research Objectives and Rationale

The first week focused on understanding the GEO dataset, inspecting its
structure, assessing the consistency of the biological samples and
exploring the expression profiles before moving into functional
interpretation. The objective was to establish a reliable working
expression matrix and understand the limitations of the available
measurements.

The analysis was restricted to protein-coding genes for the downstream
project because these genes can be linked more directly to encoded
proteins, functional annotations, interaction networks and later
structural investigation.

## 2. Dataset Retrieval and Inspection

The study used the supplementary expression data associated with
GSE283287. The transcript-level file contained 55,401 records and 21
columns, including gene and transcript identifiers, functional
annotation fields and FPKM measurements for three CFA and three naïve
samples.

The six expression columns contained no missing values. Missing values
were concentrated in annotation fields such as GO, KEGG, KO_ENTRY and
EC. This distinction was retained during data handling: missing
functional annotation was not treated as missing expression data.

The dataset was inspected for dimensions, duplicate identifiers, missing
values and column types. Expression distributions were also examined
using descriptive statistics.

## 3. Expression Distribution and Visualisation

The expression distributions were strongly right-skewed. Median
expression was zero across the six samples, while means and standard
deviations were influenced by a smaller number of highly expressed
records. Approximately 55% of records in each sample had an FPKM value
of zero.

Histograms and boxplots were generated to compare the distributions. A
log transformation, log2(FPKM + 1), was used for visualisation because
the raw expression values spanned a wide range.

An important distinction established during this stage was that similar
global expression distributions do not imply that every individual gene
has similar expression between conditions. Global distribution plots
describe the overall data, not gene-specific treatment effects.

## 4. Sample-to-Sample Correlation

Pearson correlation was calculated using log2(FPKM + 1)-transformed
expression values. Correlation coefficients across the six samples were
approximately 0.9916--0.9929, indicating highly similar overall
expression profiles.

These high correlations were not interpreted as evidence that CFA
treatment had no effect. A high overall correlation can coexist with
changes in a smaller subset of genes.

## 5. Principal Component Analysis

PCA was performed on the transposed expression matrix, with samples
represented as observations and expression records as features. The
first two principal components explained approximately 23.36% and 21.33%
of the variance, respectively, in the initial analysis.

The first two components did not show clear separation between CFA and
naïve samples. The biological replicates were dispersed in the
two-dimensional PCA space. This observation was treated as an
exploratory description rather than proof of poor sample quality or
experimental failure. The first two components represented less than
half of the total variance.

An exploratory low-expression filter was subsequently applied by
retaining records with a mean FPKM of at least 1 across the six samples.
This retained 13,341 of the original 55,401 records. The filtered PCA
was used as a secondary view of the sample structure, while the original
dataset was preserved.

## 6. Protein-Coding Gene Expression Matrix

A protein-coding subset containing 21,807 genes was used for the
gene-level expression analysis. Mean FPKM values were calculated
separately for the CFA and naïve groups using their three biological
replicates.

Expression difference and fold-change measures were calculated from
these group means. Genes were categorised by the direction of the mean
expression difference:

  Expression category     Genes   Percentage
  --------------------- ------- ------------
  Higher in CFA           8,127       37.27%
  Lower in CFA            9,305       42.67%
  No difference           4,375       20.06%

These categories describe the direction of the observed group-mean
expression difference. They are not statistically validated
differentially expressed gene calls.

## 7. Statistical and Interpretive Limitations

The supplied expression values were FPKM measurements rather than raw
gene-level counts. The project therefore did not treat these data as
suitable input for a conventional DESeq2 count-based differential
expression workflow.

The expression-direction categories were used as exploratory groups for
downstream functional analysis. They do not establish statistical
significance, causality or biological activation and suppression. The
limited number of biological replicates and the observed sample
dispersion were also retained as considerations during interpretation.

## 8. Week 1 Outcome

Week 1 established the dataset structure, expression matrix and
exploratory sample-level assessment. The protein-coding gene matrix
contained 21,807 genes, with expression-direction groups defined from
the CFA and naïve group means.

The resulting gene lists and expression measurements provided the input
for functional annotation and enrichment analysis in Week 2.

## 9. Key Outputs

-   Protein-coding gene expression matrix containing 21,807 genes.
-   Sample-level expression distribution plots.
-   Pearson correlation matrix and heatmap.
-   PCA visualisations before and after exploratory low-expression
    filtering.
-   Gene-level expression-direction categories for Higher CFA, Lower CFA
    and No difference.

## 10. Conclusion

The first week established an exploratory expression-analysis foundation
for the project. The analysis identified broad similarities in
sample-level expression profiles while also defining gene-level
expression-direction groups for subsequent annotation. All downstream
biological conclusions were treated as exploratory because the available
FPKM measurements and analysis design did not provide statistically
validated differential-expression results.
