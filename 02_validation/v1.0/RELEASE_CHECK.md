# Source checks and scope of the PL argument

Preprint 1.0 · R326 and the PL extension · December 31, 2026

## Source checks (P3)

The following checks supplement the original [literature register](PRIORITY.md).

- [Kowalick, Lafont, and Minemyer, published version, p. 384, equation (5.3)](https://people.math.osu.edu/lafont.1/KLM-GD-2019.pdf#page=12). Visual inspection confirms the term $2\sqrt{g}\log g$ inside the square, with the logarithm outside the radical. The square gives an upper estimate of order $m+g\log^2(2+g)$. The comparison with Theorem 1.2 concerns the genus term in these constructions. Both estimates are linear in the number of triangles at fixed genus.
- [Manin and Weinberger, v3, p. 6, Corollary 2.4](https://arxiv.org/pdf/2311.16389v3#page=6). The statement uses a homologically trivial cycle in a finite target, bounded geometry, and a volume bound $O(V^{1+\varepsilon})$ for each positive $\varepsilon$. It specifies no coefficient ring. Its proof uses opposite orientations. Theorem 1.1 of that paper treats PL boundaries separately. The binary result here permits new vertices and preserves the input triangles.
- [Baste, Noy, and Sau, reference 11](https://doi.org/10.1016/j.ejc.2018.02.030). The publisher lists *On the number of labeled graphs of bounded treewidth*, European Journal of Combinatorics 71 (2018), 12–21.
- [Huszár and Maria, reference 9](https://doi.org/10.4230/LIPIcs.SoCG.2026.58). The proceedings list *On Sparse Representations of 3-Manifolds*, SoCG 2026, article 58.

These checks concern the cited statements and bibliographic details. Priority beyond the comparisons in the article has not been established.

## Construction and scope of the PL result

[The formalization companion](../../05_formalization/companion-en.md) explains the objects and the hypotheses. The [integrated output](../../05_formalization/R327/check/AuditPL.log) gives the precise predicates and types.

1. **Lemma 3.1 and Proposition 5.1.** The declaration `Filling.Queue.Shell.layers327` uses the same history for the marked boundary atlas, the subdivided core, and the relative construction. It retains the possible projective end, the two final prism layers and the additional cost of $84m$.
2. **Theorem 1.2.** The declaration `Filling.Final.direct327` takes the triangulation, a coherent orientation, and the rank equation $b=2g$. It constructs the final tetrahedra with an injection of the original vertices, the marked boundary, a presentation from the fixed ball by $g$ handles, and the compatible signs. The intermediate A7 data are constructed in the proof. The signed quotient splits over the same solid. This is a constructive description of the handlebody. A classification of arbitrary presentations of genus $g$ is outside the statement.
3. **Section 5.5.** Transport along a walk from $C$ to $D$ has sign $w_C w_D$. The product description also holds above points with multiple identifications. For $g>0$ the exact rank-two price saves $216$ in the cut estimate. The [audit example](../../05_formalization/R327/CheckSavings.lean) checks the resulting volume inequality on the geometric witness. The saving applies to the dyadic upper estimate only.
4. **Theorem 1.3.** The declaration `Filling.Final.minima_and_width` gives one exceptional set for both minima and both width inequalities. The length and volume minima can have different witnesses. The universal width assertion applies to arbitrary binary fillings of the indicated types.

Theorems 1.1 and 1.2 have different outputs and load guarantees. Lean proves the explicit integer statements. The article explains the real-logarithm comparisons and the geometric terminology. The internal checks do not constitute an independent review by a PL specialist. Problem 10.1 remains open.

## Evidence for the integrated edition

The [base archive](../../05_formalization/R326/surface-fillings-lean-R326.zip) is byte-identical to the original. The local build completed 1,145 modules. The [additional build](../../05_formalization/R327/check/full.json) checked those source hashes, the matching build markers and compiled objects, and nine further modules with warnings as errors. Lean 4.35.0-rc3 at commit `470d5ce1400764999581fd26d5d72b00d990b0f4` used the same pinned dependencies.

The [base census](../../05_formalization/R326/audit/audit.json) lists 18,003 distinct names. The [extension census](../../05_formalization/R327/check/census.tsv) checks 74 additional names. The two lists are disjoint. The 34 explicit axiom queries in the combined environment overlap both censuses. Across the two lists, the only axioms found are `propext`, `Classical.choice`, and `Quot.sound`. The auxiliary census and the saving check are audit clients. They are excluded from the count of library modules.

The [source comparison](sync.log) checks 140 protected blocks against the research manuscripts after reversing the documented edits. The [companion map](companion_map.log) resolves 76 distinct declarations. The bilingual ledgers have 109 entries each. The [PDF checks](PDF_QA.json) cover 94 pages in six documents, with the reserved version DOI and repository address on each title page. This edition used Tectonic 0.17.0 and PyMuPDF 1.26.6. The [link check](LINKS.json) concerns local targets and agreement of PDF and TeX URLs.

The [replay instructions](../../03_reproducibility/README.md) distinguish checking the delivered files from a new cold build. The edition uses a local build of the base and the saved base audit. Packaging did not repeat the entire cold build on a second machine.

## Replay of the distributed sources

We extracted the nine extension sources from the combined ZIP into an empty build directory and rebuilt them against the local base objects after verifying all 1,145 sources and their build markers. The module hashes and the 34 axiom queries matched the archived report. Repeating the census and the positive-genus check reproduced both logs byte for byte. The [internal audit summary](AUDIT_RESULT.json) identifies the checks and their scope.

## Publication proof

The final reading copies and title pages carry December 31, 2026. In Section 5.5 the orientation is explicitly coherent. Lemma 7.2 uses the identity for the square of 512 once. Both languages have 101 displayed formulas. The [reversible changes](PL_EDITS.json) retain the comparison with the earlier mathematical text. No Lean source, theorem statement, or proof archive changed in this proofreading pass.

A separate [GitHub Actions workflow](../../.github/workflows/lean.yml) runs the combined replay from the ZIP. The workflow can record the result on the main branch after a successful build. The release tag and its archive retain the exact inputs to the replay.
