# Source checks and scope of the PL argument

Preprint 1.0 · R326 · December 31, 2026

## Source checks (P3)

The following checks supplement the original [literature register](PRIORITY.md).

- [Kowalick, Lafont, and Minemyer, published version, p. 384, equation (5.3)](https://people.math.osu.edu/lafont.1/KLM-GD-2019.pdf#page=12). Visual inspection confirms the term $2\sqrt{g}\log g$ inside the square, with the logarithm outside the radical. The square gives an upper estimate of order $m+g\log^2(2+g)$. The comparison with Theorem 1.2 concerns the genus term in these constructions. Both estimates are linear in the number of triangles at fixed genus.
- [Manin and Weinberger, v3, p. 6, Corollary 2.4](https://arxiv.org/pdf/2311.16389v3#page=6). The statement uses a homologically trivial cycle in a finite target, bounded geometry, and a volume bound $O(V^{1+\varepsilon})$ for each positive $\varepsilon$. It specifies no coefficient ring. Its proof uses opposite orientations. Theorem 1.1 of that paper treats PL boundaries separately. The binary result here permits new vertices and preserves the input triangles.
- [Baste, Noy, and Sau, reference 11](https://doi.org/10.1016/j.ejc.2018.02.030). The publisher lists *On the number of labeled graphs of bounded treewidth*, European Journal of Combinatorics 71 (2018), 12–21.
- [Huszár and Maria, reference 9](https://doi.org/10.4230/LIPIcs.SoCG.2026.58). The proceedings list *On Sparse Representations of 3-Manifolds*, SoCG 2026, article 58.

These checks concern the cited statements and bibliographic details. Priority beyond the comparisons in the article has not been established.

## Build with the version DOI

The six title pages carry the reserved version DOI and official repository URL. The source text of each document after the title metadata is unchanged. This Windows build used Tectonic 0.17.0 (XeTeX), Latin Modern, and PyMuPDF 1.26.6. The six build records identify the engine, pass counts, and output hashes. The English bibliography has a loose line in reference 2. The checks for overflow, missing glyphs, and unresolved references passed. The XeLaTeX instructions describe the alternative build used for the original candidate. The verification script checks the distributed files directly.

The R326 archive remains byte-identical. This edition check reconstructs the axiom census from the archived output and checks the indexed statements and source hashes. The cold compilation and the Lean replay described in the original report are historical checks.

## Geometry and formalization (P4)

The [companion](../../05_formalization/companion-en.md) distinguishes the binary boundary, the relative construction, and the direct handlebody. The [printed Lean statements](../../05_formalization/R326/raw/statements.txt) record the precise conclusions. The observations below are an internal reading of the written argument. Independent review by a PL topologist remains outstanding.

1. **Lemma 3.1.** Reversing a two-sided cut pairs disjoint boundary disks. An interior pair has two half-ball neighborhoods and a rim pair has two sectors joined along a radius. In the one-sided case the strip pairing is free. The antipodal identification on the inner disk boundary accounts for the projective component. Pairing such components leaves their parity as the number of residual ends. One must follow the actual edge identifications when a later cut crosses a cap. The two flag subdivisions multiply chamber counts by $24^2$ and boundary face counts by $6^2$.
2. **Proposition 5.1.** For height $0<t<1$, the inverse of the collar map has upper weights $\min(w_i,c)$ of sum $t$ and lower weights $(w_i-c)_+$ of sum $1-t$. For a fixed nonempty active set $I=\{i:w_i>c\}$ we have $c=(t-\sum_{i\notin I}w_i)/|I|$. Thus the weights in the join are piecewise affine, including on ties by continuity. These are the scaled weights, before division by $t$ or $1-t$. The comparison tracks the outer marked component as a set. The two final prism layers cost $16(6m+m)=112m$, giving the additional $84m$ relative to the chain construction.
3. **Theorem 1.2.** For orientable input the reverse history starts from a ball, uses only two-sided cuts, and adds $g$ handles. A twisted attachment would reverse the induced boundary orientation along a curve passing through its annulus. The two product layers restore the original boundary triangulation. Lean's Final.direct provides the A7 data and the numerical estimates. The geometric identification with the standard orientable handlebody is made in the article. This construction gives a volume bound without the uniform load guarantee of Theorem 1.1.

Theorem 1.1 has a binary chain as its witness. Corollary 5.3 concerns binary cycles. The history cost in Theorem 1.3 is restricted to routed histories, whereas its incidence width bound concerns every binary filling of the specified types. The linear-volume question under bounded load remains open.
