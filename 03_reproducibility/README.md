# Reproducing the R326 edition

Run the commands from the directory containing PUBLICATION_INDEX.json. The checks need Python 3.12, the packages in [requirements.txt](requirements.txt), and Poppler's pdftotext. The [build environment](../02_validation/v1.0/ENVIRONMENT.txt) records the versions used here.

~~~sh
python3 -m venv /tmp/surface-check
. /tmp/surface-check/bin/activate
python3 -m pip install -r 03_reproducibility/requirements.txt
bash 03_reproducibility/check.sh
~~~

The default check is offline. The [companion check](companion_map.py) resolves each abbreviated declaration against the frozen source index, checks its module in the import graph of Final326, and compares identifiers across both languages in TeX and Markdown. The [name map](../02_validation/v1.0/companion_map.log) lists the corresponding source locations.

The verifier runs without access to the private repository. It compares the edition inventory, the R326 inventory and the extracted Lean archive. It reconstructs the axiom reports from the archived outputs. It then checks the editorial changes against the research hashes, the ledger entries against the frozen index, and the numerical and combinatorial examples against the reference logs. The final pass checks bilingual formulas, cross-references, PDF layout, citation metadata and local links.

## Additional checks

~~~sh
bash 03_reproducibility/check.sh --render --certo
bash 03_reproducibility/check.sh --lean
~~~

- The raster check uses the pinned PyMuPDF build and exact RGB hashes. A different rendering stack may give different pixels.
- The [six certificates](../07_research/README.md) require Certo Math 0.40.0. The replay checks the supplied primal, exact optimum, certificate and tamper control for each input.
- The Lean option launches the [cold replay](../05_formalization/R326/README.md) in temporary space. It rebuilds all local modules with warnings treated as errors. Install the pinned toolchain through elan. Lake may download the pinned packages and Mathlib cache. See replay.sh inside the ZIP for the offline EXTERNAL_LEAN_PATH option. The external packages use compiled dependencies. The default run does not invoke Lean.

## Typesetting

For a new build use a disposable copy outside the edition. Install XeLaTeX, latexmk, Latin Modern, TikZ, and English and Spanish language support.

~~~sh
python3 03_reproducibility/build_preprint.py
python3 03_reproducibility/qa.py
python3 03_reproducibility/sync.py
~~~

These commands regenerate PDFs, Markdown, figure crops and reports. Timestamped build outputs may differ in bytes. The signed-off inventory always refers to the delivered edition. Run the offline checks on an unmodified copy. For the optional literature screen see [instructions and provenance](../02_validation/v1.0/literature/README.md).

## Preparing the public copy offline

Use this step once, from the **unnumbered** candidate. Reserve the **version DOI** in the intended Zenodo draft and verify its title, author and version. Confirm the intended public repository is https://github.com/jtraverso/surface-fillings on branch main. Use the same build environment and Certo installation as above. Set ZENODO_VERSION_DOI to the identifier without a URL prefix.

~~~sh
python3 03_reproducibility/prepare_release.py --doi "$ZENODO_VERSION_DOI" --output ../surface-fillings
~~~

The command verifies the input and works in a temporary copy. It adds the DOI and repository to six title pages and their Markdown editions, the citation and deposit files, README and publication index. It activates the planned license text in that copy, rebuilds the PDFs, refreshes the inventories and runs the full rendering and Certo checks. It retains the exact R326 archive. The destination must be new and is created only on success.

This command does not contact Zenodo, GitHub or any registry. It cannot check ownership or registration of the identifier. Check the six new title pages and the remaining source and PL review items before publication. Use the contents of the new directory as the repository root. The edition verifier expects the exact file set apart from Git internals. If files are added, perform a new editorial review and regenerate the inventory. Keep the reserved Zenodo record and the repository release coordinated to avoid duplicate deposits.
