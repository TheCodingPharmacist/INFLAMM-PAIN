# Experimental-design metadata review: GSE283287 CFA and naïve samples

**Review date:** 2026-12-25
**Scope:** GEO sample metadata and the associated Xie et al. publication/supplementary-materials listing. No FASTQ files or expression analyses were run for this review.

## Sources and sample mapping

The GEO Series record [GSE283287](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE283287) describes mouse DRG RNA-seq across pain models, with the overall design labelled “in triplicate.” The six sample records used here are:

| Condition in this project | GEO sample | GEO title | GEO treatment field |
|---|---|---|---|
| Naive | [GSM8659433](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8659433) | Naïve-rep 1 | No treatment |
| Naive | [GSM8659434](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8659434) | Naïve-rep 2 | No treatment |
| Naive | [GSM8659435](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8659435) | Naïve-rep 3 | No treatment |
| CFA | [GSM8659436](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8659436) | CFA-rep 1 | Complete Freund’s adjuvant (CFA) |
| CFA | [GSM8659437](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8659437) | CFA-rep 2 | Complete Freund’s adjuvant (CFA) |
| CFA | [GSM8659438](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8659438) | CFA-rep 3 | Complete Freund’s adjuvant (CFA) |

GEO identifies these as *Mus musculus*, wild type, dorsal root ganglion, total-RNA RNA-seq records linked to SRA. The three CFA and three naïve records are separate submitted sample/library records. A GEO record is not, by itself, proof of one independent animal.

The associated primary paper is Xie et al., “Histone lactylation regulates DOCK4 to control heat nociception and supports Dynein-mediated Nav1.7 trafficking,” *Nature Communications* 16, 7165 (2025), [DOI 10.1038/s41467-025-62343-3](https://doi.org/10.1038/s41467-025-62343-3), [PMID 40759894 / full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12322138/). Its Figure 1 describes L4–L6 DRG RNA-seq with *n* = 3 samples per group. The Methods describe CFA injection into the plantar hindpaw at 20 μL and behavioral testing on days 1, 3, and 5. The day-3 wording in the Figure 1 legend applies to a qPCR panel; the text does not map that timing to each of the six GEO RNA-seq records.

## What is established, and what remains unknown

| Question | Finding | Evidence status |
|---|---|---|
| Are there three records per condition? | Yes: three GEO records labelled naïve and three labelled CFA. | Confirmed in the GEO Series and sample records. |
| Does each record represent one animal? | Not established in the accessible record-level metadata or methods text. | Unknown. The records are not called pooled, but absence of a pooling field is not proof of individual-animal samples. |
| How many animals contributed to each library? | No animal-to-library mapping or per-library animal count is provided in the GEO sample fields. The article points to Supplementary Data for total sample size and sex; the linked workbook could not be inspected through the available text interface, and no record-to-library mapping was found. | Unresolved. Do not describe the design as three individual-animal biological replicates per group. |
| Is collection time/circadian time stated? | No time-of-day or collection-clock-time field is present in the six GEO records. | Not reported in the accessible metadata. The article’s day-3 behavioral/qPCR references do not establish clock time or the collection day for each GEO library. |
| Are treatment groups separated by sequencing batch? | GEO provides no batch identifier or batch assignment for these six records; the accessible publication methods do not describe a batch-balanced allocation for these RNA-seq libraries. | Unknown. Do not assume batch is absent or balanced. |
| Sex and age of the RNA-seq contributors? | GEO does not list these characteristics per sample. The article says supplementary data contain experiment-level sample size and sex, but those values were not mapped to the GEO sample records here. | Unresolved per library. |
| Tissue and treatment labels? | GEO calls all six samples DRG, WT; CFA records specify CFA and naïve records specify no treatment. The paper describes CFA hindpaw injection. | Confirmed at the group-description level. |

## Metadata inconsistencies relevant to reproducibility

Several GEO fields disagree with one another or with the primary paper. GEO lists the platform/instrument as Illumina HiSeq 4000, while a repeated extraction-protocol paragraph says paired-end sequencing on Illumina NovaSeq 6000. The primary paper’s RNA-seq Methods instead describe PE150 sequencing on a G400 platform using DNA nanoball library preparation. GEO’s repeated processing text also includes mouse mm8 alignment and a *Beta vulgaris* assembly label, which do not align with the mouse project or the paper’s sequencing-method description. These entries appear inconsistent; this review does not infer which GEO boilerplate fields are correct.

The sample records identify the biological tissue/treatment but do not resolve pooling, animal count, sex per library, batch, or time of collection. These limits matter because the Stage 3B v4 limma model treats six GEO expression columns as six observations. Its *n* = 3 per group is therefore a count of expression columns, not a confirmed count of independent animals. Independence of observations cannot be verified from the available metadata.

## Implications for interpretation

Describe the current comparison as three GEO sample records per group. Avoid asserting three independent animals or definitive biological replication unless the authors’ sample-to-animal mapping is obtained. Unreported pooling, time-of-day, and batch assignment remain possible design uncertainties, not proven confounders. This metadata audit does not change or invalidate the saved v4 calculations; it narrows the biological claims that can be defended from them.
