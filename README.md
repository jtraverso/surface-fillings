# Filling triangulated surfaces with bounded vertex load and the cost of cutting

**Juan Pablo Traverso Gianini · Preprint 1.0 · December 31, 2026**

[alphaXiv](https://www.alphaxiv.org/abs/2612.triangulated-surface-fillings-vertex-load) · [Release v1.0](https://github.com/jtraverso/surface-fillings/releases/tag/v1.0) · [Download the full edition](https://github.com/jtraverso/surface-fillings/releases/download/v1.0/surface-fillings-1.0.zip) · [Zenodo](https://zenodo.org/records/25820185) · [DOI 10.5281/zenodo.25820185](https://doi.org/10.5281/zenodo.25820185)

**Relleno de superficies trianguladas con carga acotada por vértice y el coste de los cortes**

| Read | English | Español |
|---|---|---|
| Article | [PDF](01_manuscript/fillings-en.pdf) · [Markdown](01_manuscript/fillings-en.md) · [TeX](01_manuscript/fillings-en.tex) | [PDF](01_manuscript/fillings-es.pdf) · [Markdown](01_manuscript/fillings-es.md) · [TeX](01_manuscript/fillings-es.tex) |
| Formalization companion | [PDF](05_formalization/companion-en.pdf) · [Markdown](05_formalization/companion-en.md) · [TeX](05_formalization/companion-en.tex) | [PDF](05_formalization/companion-es.pdf) · [Markdown](05_formalization/companion-es.md) · [TeX](05_formalization/companion-es.tex) |
| Proof ledger | [PDF](06_proof_ledger/ledger-en.pdf) · [Markdown](06_proof_ledger/ledger-en.md) · [TeX](06_proof_ledger/ledger-en.tex) | [PDF](06_proof_ledger/ledger-es.pdf) · [Markdown](06_proof_ledger/ledger-es.md) · [TeX](06_proof_ledger/ledger-es.tex) |

## What the paper proves

A cone fills a surface with one tetrahedron per triangle. Its apex meets every tetrahedron. The first question is how much volume it costs to bound that concentration while keeping the input triangles.

| Result | Guarantee | Scope |
|---|---|---|
| Theorem 1.1 | Volume $O(m+b\log(2+b))$ and load at most $21d_Y(x)$ at an original vertex. New vertices have load at most 182 for even $b$ and 1,944 for odd $b$. | Binary chain with prescribed boundary. The rank $b$ is over the field of two elements. |
| Theorem 1.2 | A triangulated handlebody with the original boundary and volume $O(m+g\log(2+g))$. | Orientable surfaces of genus $g$. This construction has a separate volume estimate and carries no uniform load guarantee. |
| Corollary 5.3 | Volume $O(m+E\log(2+E))$, loads at most $45d_Z(x)$ and 1,944. | Binary two-cycles. The excess $E$ sums the positive parts of the vertex degrees above six. |
| Theorem 1.3 | On one degree-nine family, outside a fraction at most $2^{-g}$ of types, the minimum cut length and minimum recorded volume for routed histories are each $\Theta(g\log g)$ asymptotically. Every binary filling has incidence treewidth $\Omega(g)$. | The cost bound applies to routed histories. The width bound comes from the boundary and permits linear volume. |

**Explicit estimates.** Theorem 1.3 gives $g\le6799\,\operatorname{tw} I(Q)$ in the joint estimate. The geometric bounds apply from genus one. The counting bounds improve them only at very large genera. In the joint estimate $\lfloor\log_2 g\rfloor\ge257$ suffices for volume and $\lfloor\log_2 g\rfloor\ge624$ for length. Section 8 gives both rows and the intermediate estimates.

**Problem 10.1 remains open.** The paper does not settle whether linear volume always suffices under a uniform load bound.

## Lean verification

[Cold build of v1.0 at e8d5f3963bc9](https://github.com/jtraverso/surface-fillings/actions/runs/52977988628) passed on Ubuntu. The runner rebuilt all 1,154 local modules from the distributed archive using the pinned external dependencies. Both censuses, the indexed statements, and the positive-genus check matched the reference outputs. The two censuses cover 18,077 distinct names and use only propext, Classical.choice, and Quot.sound.

## What the formalization adds

The [combined Lean archive](05_formalization/surface-fillings-lean-1.0.zip) contains the original R326 snapshot and the PL extension in R327. The [formalization index](05_formalization/INDEX.md) and [companion lookup table](02_validation/v1.0/companion_map.log) give the declarations and their source locations. The main entry for Theorem 1.2 is [Filling.Final.direct327](05_formalization/R327/Direct327.lean#L275). It starts with an oriented triangulation of rank $2g$ and produces a filling with the original boundary and a presentation by a ball with $g$ handles.

Section 5.5 explains why orientation transport between two chambers is independent of the walk. It also makes the dyadic estimate more precise for positive genus. The last cut costs 108 instead of the 324 allowed by the dyadic sum. This [saves 1,382,400](05_formalization/R327/CheckSavings.lean) in the coarser volume bound of Theorem 1.2. The stronger bound using the actual sum of cut prices remains unchanged.

- [Check results](02_validation/v1.0/AUDIT_RESULT.json) · [Audit and scope](02_validation/v1.0/RELEASE_CHECK.md) · [Axiom checks](05_formalization/R327/check/full.json) · [Base census](05_formalization/R326/audit/declarations.tsv) · [Extension census](05_formalization/R327/check/census.tsv)
- [Reproduction](03_reproducibility/README.md) · [Dependency provenance](05_formalization/DEPENDENCIES.md) · [Literature](02_validation/v1.0/PRIORITY.md) · [Internal review](02_validation/v1.0/EDITORIAL_AUDIT.md)
- [Edition index](PUBLICATION_INDEX.json) · [Checksums](04_integrity/SHA256SUMS) · [Copyright and licenses](COPYRIGHT.md)

## Guía de lectura

La primera tabla enlaza el artículo, la guía de formalización y el registro de pruebas en ambos idiomas. El [archivo conjunto](05_formalization/surface-fillings-lean-1.0.zip) conserva la base R326 y añade la construcción geométrica. El Teorema 1.2 parte de una bola marcada, adjunta $g$ asas y recupera los triángulos originales de la frontera. La sección 5.5 explica la independencia del camino al transportar la orientación y el ajuste de la estimación diádica para género positivo.

El Teorema 1.3 acota por separado los mínimos de longitud y volumen registrado, fuera de un único conjunto excepcional. La cota de ancho vale para todo relleno binario de los tipos indicados. Sigue abierta la cuestión del volumen lineal con carga uniforme.
