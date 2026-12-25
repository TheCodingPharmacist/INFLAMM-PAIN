# Installation and execution guide

## Scope and limits

This guide describes the software visible in the repository and its saved records. Python dependencies are unpinned, and the notebooks include historical cells that may still fail for reasons unrelated to paths. Required input data are not all tracked; see [`data/README.md`](data/README.md). No clean-clone, end-to-end run has been performed. The instructions below do not imply that the entire research workflow is fully reproducible.

## Python environment

The base notebook, analysis-script, validation, and historical application imports are listed in `requirements.txt`. It includes `streamlit` because the preserved `app.py` prototype imports it. Streamlit development is discontinued; the prototype is not an active project deliverable and these instructions do not recommend or claim a dashboard run. No package versions are pinned because a complete verified Python lock file is not available.

From the repository root, create and activate an isolated environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The Python version is not pinned by the repository. A saved docking-notebook environment log refers to a local Python 3.11 install; that is historical evidence, not a tested supported-version declaration.

## R environment for Stage 3B

Both R scripts use the Bioconductor `limma` package. The current audit machine reported R 4.6.2 and limma 4.0.1; these are observed local versions, not a repository lock or cross-platform verification. Install limma in an R installation with BiocManager:

```r
install.packages("BiocManager")
BiocManager::install("limma")
```

For reproducibility records, save `R.version.string` and `packageVersion("limma")` alongside future runs.

## Molecular docking dependencies

The historical docking notebook directly imports Biopython, RDKit, Meeko, Vina, ProDy, PLIP, and PyMOL. `requirements-docking.txt` lists the Python packages that can be installed as optional Python dependencies; versions are not pinned. PyMOL also needs a working external distribution/binary for the notebook's embedded visualization use.

In a separate environment, the listed optional Python packages can be requested with `python -m pip install -r requirements-docking.txt`; compiled/platform-specific failures may require the package maintainers' supported installation channel. PyMOL should be installed separately by a supported distribution because it is not in that requirements file.

Verified version evidence in project records is limited: Meeko 0.8.0 is recorded in the AKT1 validation note, AutoDock Vina 1.2.7 in the SCN10A validation note, and PLIP 3.0.1 in a saved notebook installation log. Other versions and the exact environment combination are not established. The docking notebook also contains historical `%conda`/`%pip` install cells; these mutate the active notebook environment if run. Prefer a separate environment and review those cells before executing them. Do not infer docking reproducibility from the result files alone.

## Launching notebooks

Start Jupyter Lab from the repository root so the first code cell can find the `.git` marker and `README.md`:

```sh
cd /path/to/INFLAMM-PAIN
source .venv/bin/activate
jupyter lab
```

Every top-level notebook now begins with a small root-discovery cell. It searches the kernel working directory and its parents, errors clearly if it cannot find the repository, and changes the kernel working directory to the repository root. Notebook-relative input/output paths then resolve under the checkout. Run cells in order from the bootstrap cell. Existing saved outputs have been preserved and can contain historical absolute paths. Several notebooks also have old errors or exploratory cells; clean sequential execution has not been demonstrated.

## Running scripts

The scripts locate the repository from their own file location, so their input/output resolution does not depend on the current directory. The shell must still be given a valid script path. Set `REPO` to the location of the clone; required inputs must already exist at the documented paths.

```sh
REPO=/path/to/INFLAMM-PAIN
Rscript "$REPO/scripts/exploratory_fpkm_limma_gene_biotype.R" \
  --annotation-gtf /path/to/gencode.vM35.primary_assembly.annotation.gtf.gz \
  --output-dir results/differential_expression_gene_biotype_v4_rerun
python "$REPO/scripts/validate_functional_enrichment.py"
```

Output paths given to the scripts are repository-relative even when the shell is elsewhere. The v4 R script requires the separately obtained GENCODE M35 GTF described in `data/README.md` and refuses an existing/non-empty destination; its example uses a fresh directory. The validator checks the saved historical Stage 5 `analysis_1` outputs and creates a mapping audit only if that file is absent. Stage 4 revision 1 and Stage 5 analysis 1 remain historical. Separate v4-based candidate and enrichment deliverables are available; neither reruns differential expression. The v4 enrichment script additionally requires the local GEO CFA FPKM file and GO annotation CSV described in `data/README.md`.

`app.py` is retained as a historical Streamlit prototype. Dashboard development is discontinued and no dashboard execution was part of project closure.

## Inputs and outputs

See [`data/README.md`](data/README.md) for exact Stage 3B–5 input names, GEO/GProfiler provenance, local-only assets, and outputs. In brief, a clean clone must obtain the GEO CFA FPKM file separately and regenerate or separately obtain the ignored GO annotation CSV. No raw FASTQ download is required for Stages 3B–5. Salmon and docking reference assets are separate, larger workflows with incomplete setup provenance.

The authoritative exploratory Stage 3B v4 script and result tables are under `scripts/exploratory_fpkm_limma_gene_biotype.R` and `results/differential_expression_gene_biotype_v4/`. Its GENCODE M35 GTF input must be obtained separately; see `data/README.md` for the official source, release and recorded SHA-256, then pass its path with `--annotation-gtf`. Stage 4 revision 1 and Stage 5 analysis 1 are retained historical outputs; current v4-based candidate prioritisation and enrichment have separate scripts and output directories. Example commands are:

```sh
python "$REPO/scripts/prioritise_candidates_v4.py" \
  --output-dir results/candidate_prioritisation/revision_2_v4_rebuild
python "$REPO/scripts/run_functional_enrichment_v4.py" \
  --output-dir results/functional_enrichment/v4_rebuild
Rscript "$REPO/scripts/plot_v4_publication_figures.R" \
  --output-dir results/differential_expression_gene_biotype_v4_readme_rebuild
```

The candidate script requires the saved v4 result table and revision 1 evidence matrix. The enrichment script additionally requires the local GEO CFA FPKM table and GO annotation CSV. All three scripts refuse to overwrite existing output files or directories; the example paths must be fresh. These commands have not been demonstrated from a clean clone; local inputs still prevent end-to-end execution.
