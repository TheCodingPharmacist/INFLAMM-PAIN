# Final scientific and citation audit — INFLAMM-PAIN

**Audit scope:** final literature integration for the fixed 25 mouse DRG candidates. Existing repository files, candidate source tables, relevant notebook selection code, paper database and BibTeX entries were reconciled. No new broad literature search was conducted. No raw data, notebooks, structures or original analysis files were modified.

## Decisions and verified project facts

- The current candidate table contains **25 unique genes**. All 25 CFA group means exceed their naïve group means in the source `working_shortlist_25.csv`; the matrix summaries match the source means, differences and log2 fold changes to their reported rounding. These are descriptive contrasts from three samples per group, not validated differential-expression results. No significance or pathway-activation claim is made.
- The notebook labels the 53-gene exploration pool as 40 GO-supported plus 13 additional candidates; 17 final rows carry the GO-pool origin and eight carry the additional-candidate origin. The notebook then hard-codes the 25 symbols. A complete reproducible ranking formula and intermediate candidate tables are not preserved, so the final selection cannot be reconstructed as one algorithm. The shortlist is appropriately described as exploratory and partly manually curated. Literature evaluation followed selection; it was not its original criterion.
- Literature ratings remain **2 Strong, 7 Moderate, 10 Weak and 6 Insufficient** (25 total). These ratings describe published pain/DRG evidence only. They are separate from expression, selection provenance, therapeutic potential and structural confidence.

## Citation and scientific corrections carried through

- `Slc8a3` cites Scheff and Gold (2015) for rat hindpaw CFA-related NCX3 trafficking. `Wei2024` is retained only as general ORAI1/calcium-signalling context.
- `Kcnj11` cites Luu et al. (2019) and identifies mouse spinal nerve ligation (SNL), a neuropathic model, not CFA.
- `Ngfr` no longer inherits Lin et al. (2011) TrkB/NTRK2 evidence. `Prkaca` no longer cites Wei et al. (2024); `Pten` no longer cites Liang et al. (2013); `Src` no longer cites Ferrari or Zhao; `Braf` no longer cites Amaya as candidate-specific evidence; `Map2k1` has no candidate-specific Amaya/Utreras citation; and `Kif5a` no longer cites Wang et al. (2021) FGF13 work.
- Zhao et al. (2010) is labelled EFNB2 ligand/Eph-family context, not direct EPHB2 or EPHA4 receptor validation.
- UniProt accessions are stored separately as protein identity metadata. They are not used as literature evidence.
- The BibTeX key is consistently `Wu2016` (not `WU2016`). `Triptonide2020` refers to Ling et al. (2020); `ScheffGold2015NCX3` and `Luu2019KATP` resolve to the intended papers. Scheff and Luu titles are complete in the database.

## Access and citation checks

The database contains 15 papers: 12 essential papers and three clearly separated supporting papers. All 15 are classified `REPOSITORY` and carry full author/title/year/journal/volume/issue/pages-or-article-number/DOI/PMID/PMCID metadata, article, PMC full-text and PDF URLs, claim text, source locator and BibTeX key. The essential guide preserves exactly 12 required readings; Ling, Scheff/Gold and Luu are listed separately. Access classifications and metadata are carried forward from the existing full-text verification; this integration pass checked cross-file metadata, keys and URL fields rather than re-opening every external link live.

The database’s 15 paper keys all resolve in `references.bib`; all matrix article keys also resolve. The corrected database preserves the exact Scheff and Luu article titles. The bibliography retains its eight existing tool/dataset/method entries and contains no duplicate citation keys. Report prose uses author-year citations; the matrix/database use BibTeX keys for traceability.

## Deliverables reconciled

The report chapter, mechanistic synthesis, candidate matrix, prioritisation, researcher defence guide, essential reading guide, focused search log, paper database and bibliography use aligned gene classifications and evidence boundaries. The final justification covers all 25 genes and separates observed expression summaries, published evidence, interpretation and hypothesis. The defence guide provides plain-language candidate summaries, examiner questions and terminology.

## Remaining limits

The project has three samples per group, supplied FPKM values, bulk DRG tissue and no validated formal DEG analysis in the current comparison. It cannot identify the cell type responsible for a bulk expression difference. Literature models differ by species, CFA site, tissue, pain condition and timepoint. Transcript abundance does not establish protein abundance, phosphorylation, channel current or activity. Several candidates retain weak or insufficient candidate-specific evidence. GO/KEGG enrichment does not establish pathway activation; STRING links may be functional rather than direct physical interactions; AlphaFold confidence is not biological validation; and docking does not prove binding or therapeutic effect.

## Readiness

The literature chapter and supporting files are ready for researcher review and integration into the undergraduate report, subject to the researcher checking the original project’s experimental metadata and adapting citation formatting to the final report template. The project’s candidate selection remains exploratory, and the evidence gaps above should remain visible in any presentation or conclusion.
