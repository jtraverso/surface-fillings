# Reproducing Preprint 1.0

Run the commands from the directory containing PUBLICATION_INDEX.json. The checks need Python 3.12, the packages in [requirements.txt](requirements.txt), and Poppler's pdftotext. The [build environment](../02_validation/v1.0/ENVIRONMENT.txt) records the versions used here.

```sh
python3 -m venv /tmp/surface-check
. /tmp/surface-check/bin/activate
python3 -m pip install -r 03_reproducibility/requirements.txt
bash 03_reproducibility/check.sh
```

The default check is offline. The [companion check](companion_map.py) resolves each abbreviated declaration against the frozen source index, checks its module in the import graph of Final326 or AuditPL, and compares identifiers across both languages in TeX and Markdown. The [name map](../02_validation/v1.0/companion_map.log) lists the corresponding source locations.

The verifier runs without access to the private repository. It compares the edition inventory, the R326 inventory and the extracted Lean archive. It reconstructs the axiom reports from the archived outputs. It then checks the editorial changes against the research hashes, the ledger entries against the frozen index, and the numerical and combinatorial examples against the reference logs. The final pass checks bilingual formulas, cross-references, PDF layout, citation metadata and local links.

## Additional checks

```sh
bash 03_reproducibility/check.sh --render --certo
bash 03_reproducibility/check.sh --lean
```

- The raster check uses the pinned PyMuPDF build and exact RGB hashes. A different rendering stack may give different pixels.
- The [six certificates](../07_research/README.md) require Certo Math 0.40.0. The replay checks the supplied primal, exact optimum, certificate and tamper control for each input.
- The Lean option launches the [integrated cold replay](../05_formalization/R327/replay.sh) in temporary space. It rebuilds all local modules with warnings treated as errors. Install the pinned toolchain through elan. Lake may download the pinned packages and Mathlib cache. See replay.sh inside the ZIP for the offline EXTERNAL_LEAN_PATH option. The external packages use compiled dependencies. The default run does not invoke Lean.

## Typesetting

For a new build use a disposable copy outside the edition. Install XeLaTeX, latexmk, Latin Modern, TikZ, and English and Spanish language support.

```sh
python3 03_reproducibility/build_preprint.py
python3 03_reproducibility/qa.py
python3 03_reproducibility/sync.py
```

These commands regenerate PDFs, Markdown, figure crops and reports. Timestamped build outputs may differ in bytes. The signed-off inventory always refers to the delivered edition. Run the offline checks on an unmodified copy. For the optional literature screen see [instructions and provenance](../02_validation/v1.0/literature/README.md).

## Combined Lean archive

Extract [surface-fillings-lean-1.0.zip](../05_formalization/surface-fillings-lean-1.0.zip) into an empty directory. Leave the inner R326 ZIP in its original location. On Linux with Bash, Python 3, GNU coreutils, unzip and elan, run `bash R327/replay.sh` from that directory.

The script creates a temporary directory and prints its path. It verifies the base digest, builds 1,145 local modules, builds the nine modules listed in R327/modules.txt, and runs both censuses. It compares the positive-genus check, the base audit and the 82 printed statements with the archived results. For a local dependency cache, export EXTERNAL_LEAN_PATH as a colon-separated list of absolute paths to the nine pinned packages' compiled Lean libraries. No project objects should be present there. Set JOBS=1 to reduce peak memory. The default offline edition check only validates the archived evidence.

The [base build environment](../02_validation/v1.0/ENVIRONMENT.txt) describes the original snapshot. The [edition check](../02_validation/v1.0/RELEASE_CHECK.md) records the toolchain and typesetting choices for this edition. The DOI is already in the six documents. The preparation script belongs to the earlier unnumbered candidate.

## GitHub Actions

The [manual workflow](../.github/workflows/lean.yml) uses a standard public Ubuntu runner. The [CI script](ci_lean.sh) verifies the edition hashes, extracts the combined proof archive and fetches the required external Mathlib imports at the locked revisions. It starts the replay with no compiled objects from this project. Set the optional record flag only for the first run by the owner on main at the reviewed tag. If the build and audits pass, a separate job updates the README and its checksum on main. The tagged files stay fixed.
