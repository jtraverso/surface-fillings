# Filling triangulated surfaces with bounded vertex load and the cost of cutting

**Juan Pablo Traverso Gianini · Preprint 1.0**

[DOI 10.5281/zenodo.25820185](https://doi.org/10.5281/zenodo.25820185) · [GitHub](https://github.com/jtraverso/surface-fillings)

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

## Reviewing the edition

**Scope of verification.** Lean proves the binary filling estimates and supplies the finite data and bounds for the handle construction. The PL interpretation in Lemma 3.1, Proposition 5.1, and Theorem 1.2 uses the written argument. See the [source checks and scope of review](02_validation/v1.0/RELEASE_CHECK.md).

Start with the article. The companion explains how the geometric arguments relate to the Lean certificates. The ledger locates each statement by module and line. The [formalization index](05_formalization/INDEX.md) locates the same statements inside the extracted archive. The [companion lookup table](02_validation/v1.0/companion_map.log) expands the abbreviated Lean names. The source files, checksums and audit reports can be read offline.

- [Lean sources and replay archive](05_formalization/R326/surface-fillings-lean-R326.zip) · [Printed statements](05_formalization/R326/raw/statements.txt) · [Dependency provenance](05_formalization/DEPENDENCIES.md)
- [Internal review](02_validation/v1.0/EDITORIAL_AUDIT.md) · [Literature and scope](02_validation/v1.0/PRIORITY.md) · [Reproduction](03_reproducibility/README.md)
- [Edition index](PUBLICATION_INDEX.json) · [Checksums](04_integrity/SHA256SUMS) · [Copyright and licenses](COPYRIGHT.md)



## Guía de lectura

La interpretación geométrica PL del Lema 3.1, la Proposición 5.1 y el Teorema 1.2 se justifica en el artículo. El [registro de revisión](02_validation/v1.0/RELEASE_CHECK.md) delimita el alcance de los certificados formales.

La primera tabla enlaza el artículo, la guía de formalización y el registro de pruebas en español. El [índice de Lean](05_formalization/INDEX.md) permite comprobar los enunciados exactos. La cota de coste del Teorema 1.3 se refiere a historias con rutas. La cota de ancho vale para cualquier relleno binario de los tipos indicados y es compatible con volumen lineal.
