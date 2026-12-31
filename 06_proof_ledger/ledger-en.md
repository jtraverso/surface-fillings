# Proof ledger

Juan Pablo Traverso Gianini · Preprint 1.0 · December 31, 2026

[DOI 10.5281/zenodo.25820185](https://doi.org/10.5281/zenodo.25820185) · [GitHub](https://github.com/jtraverso/surface-fillings)

Independent researcher, Santiago, Chile · [jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

[PDF](https://github.com/jtraverso/surface-fillings/blob/main/06_proof_ledger/ledger-en.pdf) · [LaTeX](https://github.com/jtraverso/surface-fillings/blob/main/06_proof_ledger/ledger-en.tex) · Use the PDF for the original typesetting and equation numbering.

Use the manuscript number to find a claim. Each entry gives a Lean name followed by its module and source line in the frozen archive. All declaration names start with `Filling.`, omitted below. Module names refer to paths under `src/`. Replace each dot with a slash and append `.lean`.

The first 29 groups use 82 distinct names from R326. The final page adds ten names from the extension. A single line can be a definition or an intermediate step. Read all the lines for the claim together. The companion explains where the geometric interpretation and the estimates with real logarithms enter.

### Theorem 1.1 · Input and prescribed boundary
`PLInput.Triangulation` · `Filling.PolygonInput 127`

`Queue.Shell.ChainResult290` · `Filling.StellarResult 54`

`Queue.Shell.budget326` · `Volume326 10`

`Queue.Shell.realized326` · `Volume326 37`

`Queue.Shell.surface326` · `Volume326 51`

### Theorem 1.1 · Summed budget and uniform bound
`Final.full` · `Schedule326 9`

`Final.scale_full` · `Log326 38`

`Queue.Shell.strict_gain` · `Volume326 12`

`Final.envelope` · `Log326 64`

### Theorem 1.2 · Orientable route, A7 certificate and direct volume
`Final.orientable` · `Schedule326 92`

`Triples.A7` · `Filling.AllAssemblies 14`

`Final.direct` · `Schedule326 99`

### Theorem 1.2 · Even ranks, dyadic estimate and uniform bound
`Final.evenCost` · `Schedule326 12`

`Final.oriented_savings` · `Schedule326 35`

`Dyadic.price` · `Dyadic312 11`

`Dyadic.bound` · `Dyadic312 12`

`Final.scale_even` · `Log326 51`

`Final.envelope` · `Log326 64`

### Theorem 1.3 · Family, paths and simultaneous upper bounds
`Contrast.Family.sites294` · `Filling.SiteCertificate 39`

`Flexible.Path` · `Flexible311 13`

`Final.feasible` · `Schedule326 119`

`Final.history_scale` · `Final326 14`

`Final.upper_all` · `Final326 41`

### Theorem 1.3 · Lower bounds for every history
`FirstMesh.universal` · `Trace313 63`

`FirstMesh.compensation` · `Charge314 39`

`Compact.Joint.baselines` · `Threshold325 15`

`Compact.Joint.genus_one` · `Tails325 77`

### Theorem 1.3 · First exceptional set and gain in volume
`Compact.Joint.rate` · `Record325 17`

`Compact.Joint.first` · `Tails325 16`

`Compact.Joint.first_row` · `Tails325 21`

`Flexible.bounds` · `Tails311 23`

`Final.gains` · `Final326 26`

### Theorem 1.3 · Joint exceptional set and transfer to all fillings
`Compact.Joint.joint` · `Tails325 18`

`Final.joint_all` · `Final326 50`

`FinalWidth.Hard` · `Width326 108`

`FinalWidth.shadow` · `Width326 112`

`FinalWidth.filling` · `Width326 147`

### Lemma 2.1 · Weight estimate, short cut and price
`Final.room3` · `Cut326 27`

`Final.search` · `Cut326 42`

`Final.limit` · `Cut326 80`

`Final.toll` · `Cut326 12`

`Final.toll_mono` · `Cut326 14`

### Definition 2.2 · Routed histories and physical ordering
`Flexible.Path` · `Flexible311 13`

`Flexible.embed` · `Flexible311 28`

`Product.physical_turns` · `Filling.PhysicalTurns 10`

### Proposition 2.3 · Accounting for the product layers and cuts
`Flexible.account` · `Flexible311 52`

`Final.schedule` · `Schedule326 47`

`Final.orientable` · `Schedule326 92`

### Lemma 3.1 · Intermediate complex, marking and topology
`Paper.intermediate` · `MainResults 96`

`Queue.Shell.input326` · `Volume326 18`

`Triples.finish283` · `Filling.SubdivisionGlobal 27`

`Triples.close286` · `Filling.AllAssemblies 35`

### Lemma 4.1 · Sphere filling and PL certificate
`Queue.Shell.ball` · `Filling.PaidBall 45`

`Queue.Shell.ball_PL291` · `Filling.SwitchPL 68`

### Proposition 5.1 · Marked layers, boundary charts and relative volume
`Queue.Shell.surface_marked326` · `Volume326 76`

`Queue.Shell.A9Result326` · `Volume326 109`

`Queue.Shell.a9_full326` · `Volume326 127`

### Remark 5.2 · Comparison of constructions
`Final.direct` · `Schedule326 99`

`Queue.Shell.surface326` · `Volume326 51`

`Queue.Shell.a9_full326` · `Volume326 127`

### Corollary 5.3 · Binary cycle, component cost and two budgets
`Pairs.Cycle` · `Pair300 11`

`Pairs.Fills` · `Adaptive301 53`

`Pairs.Closing.installments` · `Cycles326 39`

`Pairs.Closing.improved` · `Cycles326 36`

`Pairs.Closing.adaptive` · `Cycles326 104`

`Pairs.Closing.adaptive53` · `Cycles326 149`

### Corollary 5.3 · Sparse excess and degree at most six
`Pairs.Closing.linear_estimate` · `Cycles326 107`

`Pairs.Closing.linear53` · `Cycles326 155`

`Pairs.Closing.six53` · `Cycles326 162`

### Lemma 6.1 · Recovering the generating pair and counting types
`Contrast.Family.sites294` · `Filling.SiteCertificate 39`

`Mark.faithful` · `Supply301 63`

`Sparse.supply` · `Supply312 31`

### Lemma 7.1 · Reading the terminal record
`Compact.Terminal.endReader` · `End324 26`

### Lemma 7.2 · Reading overlapping caps
`Compact.BinaryRim.terse` · `Load323 94`

### Lemma 7.3 · Reading a product layer
`Compact.Joint.universal` · `Read325 42`

### Lemma 8.1 · Joint record and cost
`Compact.Joint.encode` · `Encode325 17`

`Compact.Joint.layer` · `Price325 22`

`Compact.Joint.pack` · `Record325 25`

`Compact.Joint.rate` · `Record325 17`

### Proposition 8.2 · Exceptional sets of unmarked types
`Compact.Joint.frontierAll` · `Record325 105`

`Compact.Joint.fractionAll` · `Record325 76`

### Corollary 8.3 · Half the types and a witness
`Compact.Joint.half_types` · `Threshold325 40`

`Compact.Joint.witness` · `Tails325 113`

### Lemma 8.4 · Trace and support constraints
`FirstMesh.trace_map` · `Trace313 15`

`FirstMesh.traceHyp` · `Trace313 40`

`FirstMesh.universal` · `Trace313 63`

`FirstMesh.compensation` · `Charge314 39`

### Section 8 · Comparison with the baseline costs
`Compact.Joint.baselines` · `Threshold325 15`

`Compact.Joint.above_trace` · `Threshold325 26`

`Compact.Joint.crossover` · `Tails325 103`

### Lemma 9.1 · Counting records
`Paper.dictionary` · `MainResults 330`

### Proposition 9.2 · Typical boundary width and incidence transfer
`FinalWidth.typical` · `Width326 115`

`FinalWidth.shadow` · `Width326 112`

`Width.Bags.narrow` · `Side312 68`

`FinalWidth.filling` · `Width326 147`

### Section 10 · Uniform integer estimates
`Final.scale_full` · `Log326 38`

`Final.scale_even` · `Log326 51`

`Final.envelope` · `Log326 64`

`Pairs.Closing.linear53` · `Cycles326 155`

### Geometric and joint conclusions
The following locations are relative to R327. For Lemma 3.1 and Proposition 5.1 the same history gives both the atlas and the volume estimate.

`Queue.Shell.history327` · `Relative327 15`

`Queue.Shell.layers327` · `Relative327 61`

Theorem 1.2. The fixed ball, transport of signs, the marked boundary and the final tetrahedron count refer to the same solid.

`Handle.from_fixed_ball327` · `MarkedBall 40`

`Seams327.productChart` · `SeamOrientation 14`

`sheetChart327` · `Direct327 76`

`fullSkin327` · `Direct327 106`

`Triples.boundaryCopy327` · `Direct327 161`

`Triples.physical327` · `Direct327 235`

`Final.direct327` · `Direct327 275`

Theorem 1.3. Both minima and both width estimates hold outside a single exceptional set.

`Final.minima_and_width` · `JointCosts 13`

### Limits of the index
Remark 5.2 compares the three preceding constructions. Problem 10.1 remains open here. For the exact types and axiom dependencies, see `raw/statements.txt` and `endpoints.tsv` under `05_formalization/R326`.
For the extension, see `R327/check/AuditPL.log` and `R327/check/census.tsv`.
