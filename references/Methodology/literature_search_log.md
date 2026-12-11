# Targeted literature search log

**Search date:** 11 December 2026
**Task:** conduct a focused literature review of the documented rationale and biological plausibility of the 25 fixed mouse candidates. This was not a formal systematic review and did not aim to be exhaustive.
**Priority source policy:** PubMed for metadata/discovery; PMC and legitimate institutional copies for accessible full text. DOI/title/PMID/PMCID were cross-checked on PubMed or the PMC article. Full text and PDF endpoints were opened/inspected through PMC result pages. The current paper-level database records each retained source as `REPOSITORY` and links its full text and PDF; the access tally below refers only to the curated 15-paper collection.

## Search strings

Initial query batches (PubMed/PMC-focused web search):

- `mouse CFA dorsal root ganglion transcriptome inflammatory pain`
- `CFA DRG mouse inflammatory pain nociceptor excitability cytokine`
- `CFA mouse DRG Scn10a Nav1.8 inflammatory pain`
- `FGF13 DRG sensory neuron inflammatory pain NaV channel`
- `GRIN1 NR1 DRG inflammatory pain satellite cells`
- `NTRK2 TrkB BDNF CFA DRG inflammatory pain`
- `EDN1 endothelin sensory neuron mouse DRG pain`
- `TGF-beta1 primary sensory neuron inflammatory pain DRG`
- `Ephrin-B2 nociceptor CFA inflammatory pain EphB2`
- `mTOR Akt CFA DRG inflammatory pain phosphorylation`
- `PGE2 calcium entry DRG CFA peripheral sensitization`
- `CFA DRG ERK MAPK COX-2 cytokines`

Candidate family follow-up searches were run for sodium channels, neurotrophins, NMDA, endothelin, TGFβ, Eph/ephrin, MAPK, PI3K-AKT-mTOR, calcium entry, and selected transport/vesicle proteins. No exhaustive search was conducted for every gene synonym because initial evidence was already sufficient to identify which candidates had direct evidence and which remained weakly supported.

## Inclusion and exclusion

Included primary experimental studies with (a) mouse CFA-DRG or CFA-sensory evidence; (b) closely related inflammatory DRG/sensory-neuron perturbation evidence; or (c) a necessary mechanistic context for a shortlisted protein. Studies were prioritized when they reduced uncertainty about directness, model, cell type, or expression-versus-function interpretation. Reviews were not used as primary support in the 12-paper essential list. Non-CFA pain models are clearly labeled. Studies whose abstract alone did not support the claim were not used for that claim. No paywalled-only paper is designated essential.

## Retained collection and access tally

- **Unique papers retained:** 15 (12 essential and 3 supporting/gap-closing papers).
- **Full text verified free via PMC/repository:** 15.
- **Abstract-only retained:** 0.
- **Paywall-only retained:** 0.
- **Access unverified retained:** 0.

These are counts of the curated retained collection, not a count of every search result encountered. No comprehensive tally of excluded abstract-only or paywalled search results was recorded; those results were not used as evidence. Supporting records are Ling et al. (2020) for AKT (PMC7718987; PMID 33293856), Scheff & Gold (2015) for NCX3/Slc8a3 (PMC4452551; PMID 26041911), and Luu et al. (2019) for Kcnj11/KATP in SNL (PMC6539735; PMID 31067750). Each provides qualified context, not equivalent validation in this mouse CFA dataset. See `essential_reading_guide.md` for direct article/PDF links and section/figure reading notes. The BibTeX file `references.bib` retains the pre-existing entries and includes keys for the curated paper records.

## Decision notes

- The direct CFA-DRG studies are not interchangeable: intraplantar CFA, periganglionic CFA, acute versus chronic timepoints, and male-only designs answer different questions.
- FGF13 and SCN10A/NaV1.8 have especially clear DRG excitability mechanisms, but expression change in GSE283287 remains descriptive and unvalidated.
- Several shortlist proteins are pathway nodes with evidence for pathway activation (often phosphorylation) rather than candidate-specific transcript manipulation.
- Search terms were not used to make a candidate appear supported when only family-level or broad GO/STRING evidence was found; such entries are explicitly rated Weak or Insufficient.
- Project STRING associations and AlphaFold structures are not literature evidence for pain causality or ligandability.

## Focused gap closure

Follow-up searches found full-text, legally accessible studies relevant to NCX3/Slc8a3 and Kcnj11. Scheff & Gold (2015) studied rat CFA and NCX activity/NCX3 trafficking in sensory-afferent compartments. Luu et al. (2019) studied mouse SNL and Kcnj11 isoforms/KATP function. These papers were added as qualified related evidence. Searches did not yield verified candidate-specific full-text support in this focused pass for Fgfr1, Epha4, Ppp3ca, Cplx1, Snapin or Kif5a; these remain classified Insufficient in the current 25-gene matrix rather than being padded with generic mechanism citations.
