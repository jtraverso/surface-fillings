# Formalization companion to Filling triangulated surfaces

Juan Pablo Traverso Gianini · Preprint 1.0 · December 31, 2026

[DOI 10.5281/zenodo.25820185](https://doi.org/10.5281/zenodo.25820185) · [GitHub](https://github.com/jtraverso/surface-fillings)

Independent researcher, Santiago, Chile · [jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

[PDF](https://github.com/jtraverso/surface-fillings/blob/main/05_formalization/companion-en.pdf) · [LaTeX](https://github.com/jtraverso/surface-fillings/blob/main/05_formalization/companion-en.tex) · Use the PDF for the original typesetting and equation numbering.

## 1 Reading a certificate
A reader who wants to check Theorem 1.1 can start with `Queue.Shell.surface326`. Its conclusion names two definitions. Open `ChainResult290` to see what the filling must do at every triple and every vertex. Open `budget326` to see the exact cost. The witness in this theorem is a finite chain. The witness in Theorem 1.2 records how to attach handles. The two uses of the same cutting argument lead to different guarantees.

We omit the prefix `Filling.` and shorten names when the remaining suffix identifies a single declaration. The proof ledger gives the module and line number of each entry. In the frozen archive, `Final326` imports the mathematical results and `Audit326` imports that module and runs the last group of axiom queries. The default Lake target `Filling` covers the base library alone.

## 2 Input and output conventions
`PLInput.Triangulation` takes nonempty facets, a preconnected barycentric carrier, and a cyclic enumeration of the link at each vertex. The polygon condition identifies all incident facets and implies their cardinality is three. The chain complex in `SurfaceRank` uses functionals on edge cochains. Evaluation at one edge reads its coefficient. The quotient dimension is computed over $\mathbb F_2$, including for nonorientable surfaces.

`Boundary288` tests every three-element subset of the target vertex type. An odd coface count is equivalent to membership in the copied boundary. Restricting the target to its support gives a finite type of size at most four times the number of tetrahedra. Thus the theorem permits new vertices and preserves the identities of all input vertices. It places no manifold condition on the resulting chain.

### 2.1 Why both main results apply to the same surfaces
The family in Section 6 initially provides a `PLInput.Surface`. Its link hypothesis is preconnectedness of the link carrier. The input to Theorem 1.1 asks for an actual cyclic enumeration. The conversion works on every such surface.

For a vertex $x$, `Links.nearLoop` uses the two triangles at each edge to give every neighbor degree two in the link. A subset constant across link edges is constant on the link by `PLInput.propagate`. To orient this cycle, `Links.turn` prescribes one step $a\to b$. If $c$ is the other neighbor of $a$, the triangular case is immediate. Otherwise delete $a$, replace the two edges by $cb$, orient the shorter cycle with $c\to b$, then insert $a$ between them. This reuses `Queue.Shell.cut288`.

The resulting permutation has one orbit because its two directions exhaust the neighbors at each vertex. The functions `Links.linkOrder` and `Links.polygonal` recover all incident triangles. The equality in `Links.realize` holds by reflexivity. The earlier application in `Links.family_fill` preserves area $72g+30$ and rank $2g$.

## 3 How the cost follows the rank
At rank $a>0$, the same cut meets two length bounds. The first counts the available vertices. The second comes from two walks with the same initial dart and destination. We therefore pay the smaller price. A product layer preserves the rank, whereas a cut decreases it. The sum can charge each positive rank at most once.
$$
 \lambda(a)=\min\{53a+2,108\lceil\log_2(3a)\rceil\},\quad
 \mathcal B(b)=\sum_{i=1}^b\lambda(i),\quad
 \mathcal D(g)=\sum_{i=1}^g\lambda(2i).
$$
The corresponding definitions are `Final.toll`, `Final.full` and `Final.evenCost`. The last sum suffices for an orientable surface because each cut removes two units of rank. With $u(n)=\lfloor\log_2(n+1)\rfloor$, the declarations `scale_full` and `scale_even` give
$$
 \mathcal B(b)\le140b u(b),\qquad \mathcal D(g)\le187g u(g).
$$
### 3.1 Binary chain and relative PL construction
Write $\varepsilon=b\bmod 2$. The prescribed boundary in `surface326` costs at most
$$
\begin{aligned}
 U(m,b)&=164794m+326400\mathcal B(b)+1958400b+9396\varepsilon\\
       &\le164794m+47663796b u(b).
\end{aligned}
$$
The second line follows from `Final.envelope`. The pointwise bounds are $21d_Y(x)$ and $\max\{182,1944\varepsilon\}$ for original and new vertices, respectively. When $b$ is odd, sealing a projective end makes the binary boundary exact. In Proposition 5.1 the relative construction retains that end. Its certificate `Queue.Shell.a9_full326` includes the marked boundary comparison and the bound $U(m,b)+84m$ on the final number of indices.

### 3.2 Direct handlebody
In `Final.direct` the hypotheses give a coherent integral orientation of the faces and rank $2g$. The conclusion supplies a geometric certificate `Triples.A7` with zero residual ends and the inequalities
$$
 L\le \mathcal D(g),\qquad 576p+112m\le3312m+6400\mathcal D(g).
$$
The exterior collar costs $112m$. For $g\ge1$, `Final.oriented_savings` retains the difference $324-108=216$ at rank two. Multiplying by $6400$ reduces the estimate $691200J(g)$ by $1382400$. The alternative estimate in `Final.envelope` is $1196800g u(g)$. Neither estimate imposes a load bound.

### 3.3 Geometry and marks
The intermediate model records chambers, the gluing permutations, vertex links, local charts, and the exposed components. For a two-sided history the handle description applies to this model. The comparison for the final relative construction runs to the flag model with a return collar. It includes a PL identification of that return with a product and the absorption of two further layers on the original component. The outer marked surface is carried as a set under absorption. The other component is tracked by exposed faces and equalities of names. We do not assert a single pointwise comparison fixing both components through every stage. The project uses finite covers of graphs of maps by compact convex pieces to express piecewise linearity.

### 3.4 Checking the links in the double
For the terminal sphere the formal argument removes a face and splits the resulting disk along free sides. Each shared arc of $k=1,2$ edges meets at least $k+1$ vertices because the triangle has distinct corners. Euler characteristic one forces both pieces to be disks meeting exactly along the arc. The next check tracks the links as identifications are restored.

One can check the local manifold condition during the gluing. In the double across the free faces, let $C$ be the flags of the first subdivision. For a nonempty color set $A$, write $n_A$ for the number of classes with those colors protected. Put $r=\sum_i n_{\{i\}}$ and $v=\sum_{|A|\ge2}|A|n_A$. Each chamber of the second subdivision is indexed by a chain of four nonempty color sets. Its unique singleton specifies its root. Thus $r$ counts roots, while $v$ counts pairs consisting of a root and a neighbor of that root. Write $b_x$ for the first mod-two Betti number of the link at root $x$. Summing (2.1) over the root links gives
$$
 24|C|+4r=2v+2\sum_x b_x .
$$
The factor 24 counts the new chambers over each first flag. Each contributes one triangle to a root link. The other links are subdivisions of spheres around faces of positive dimension. On sewing a pair of patches, affected protected classes meet their partners in distinct pairs. In the double a class has two lifts unless it reaches a free face. Only paired classes still meeting the free boundary contribute to the drop. If $r$ drops by $j_0$, then $v$ drops by at most $2j_0$. Each lost incidence projects to a lost root and is specified by one of the two rim directions there. At an edge midpoint these choices are its endpoints. For a closed component there is no rim. This preserves $24|C|+4r\le2v$, so all the nonnegative $b_x$ vanish. The root links are connected closed surfaces. Rank zero makes each of them a sphere.

### 3.5 Which solid does the construction give?
The distinction between a record of the cuts and a filling matters here. In `Final.direct327` the input consists of the triangulation, a coherent orientation, and the equation $b=2g$. The conclusion `Triples.DirectFilling327` gives the final tetrahedra together with an injection of the original vertices. The image of each input triangle is an exposed triangle. The map in `Triples.boundaryCopy327` extends barycentric coordinates by zero and recovers them by restriction.

The starting ball is the cone over the sphere made of two disks. The map in `Handle.terminal_marked327` takes the terminal surface onto the base of this cone. Transporting each handle attachment along that map gives `Handle.from_fixed_ball327`. After the two prism layers have been absorbed, `fullSkin327` identifies the whole boundary of the atlas with the marked surface. The parity equation $b=2g$ excludes any additional projective end.

To see why a choice of route through the chambers is immaterial, consider a walk from $C$ to $D$. The crossing factor is computed from the two omitted face indices and the gluing permutation. The product of the factors is $w_Cw_D$ by `Seams327.transport`. In particular, a closed walk never interchanges the sheets. The pointwise relabeling in `Seams327.productChart` descends through the quotient in both directions. Its specialization `sheetChart327` lies over the same solid that carries the boundary. The proof in `Triples.physical327` assembles these data. This is a presentation by a ball and attached handles. A classification of all PL presentations of a fixed genus is unnecessary here.

For the relative construction, `Queue.Shell.history327` retains the routed history and its actual cost. In `Queue.Shell.layers327` the same history supplies the boundary atlas of Lemma 3.1, the injective face table and the layers of Proposition 5.1. The marked surface is tracked as a set. The extra end, when present, retains its face labels.

## 4 Binary two-cycles
The input `Pairs.Cycle` requires distinct triples and even incidence at every pair. The construction in `Pair300` assigns a separate key to each matched pair of sides. The formal proof first forms the flags and then separates the vertex links on closed parts. The paper separates the corners first. In both descriptions the original names, paired sides and triangles specify the flags. In `Rank312`, `Pairs.Pairing.four` finds four distinct old names in each component. With $f_i=6m_i$ flags, `paid_rank` gives $12(b_i+2)\le f_i$. The other estimate uses weight one at old vertices in `Excess301`.

Put $E=\sum_x(d_Z(x)-6)_+$, $r=\lfloor m/2\rfloor$ and $e=\lfloor E/6\rfloor$. The theorem `Pairs.Closing.adaptive53` supplies a single witness for the smaller of two budgets. The shared term pays for subdivision and the return to the original names.
$$
 |Q|\le988768m+\min\left\{
 \begin{aligned}
 &1967796r+326400\mathcal B(r),\\
 &30192000r+326400\mathcal B(e)
 \end{aligned}\right\}.
$$
The loads are at most $45d_Z(x)$ and $1944$. For an integer $C\ge0$ with $Et_E\le Cm$, where $t_E=2+\lceil\log_2\max\{1,E\}\rceil$, the theorem `Closing.linear53` gives $(16084768+5875200C)m$. If every degree is at most six, `Closing.six53` gives $16084768m$. Section 10 derives the estimate with $E\log_2(E+1)$ from the second branch on paper. The weighted calculation over the reals is also separate.

## 5 Which histories does the count cover?
The type `Quotient F.shape` counts each unmarked type once. A history in `Flexible.Path` may select an admissible atlas at each layer. The rows must still follow the physical cut. A short record for even one presentation puts its type in the exceptional set. Outside that set the lower bounds therefore apply to every allowed history of every presentation.

The simultaneous upper bound has the opposite quantifier. For each presentation of a surface with $m=72g+30$ faces, `Final.upper_all` constructs one history with $L\le\mathcal D(g)$. At genus zero it has $p=30$. For $g>0$, it satisfies
$$
 9p+3692\le100\mathcal D(g)+3600g,\qquad L\le187g u(g),\quad p\le2238g u(g).
$$
### 5.1 A bound without exceptional types
The namespace `FirstMesh` uses the two banks of the actual cut. In `Class313`, a cycle has equal coefficients on the two darts of each edge and even incidence at each vertex. The quotient is by jumps of face labelings. In `Fan313` the numbered positions on each bank identify the spoke whose slope is added at a rim vertex. The induction in `Lift313` thus works even when later cuts cross earlier caps. It proves linear independence in this concrete homology group.

The map in `FirstMesh.trace_map` lands in the image of the cycle space on the affected vertices. In `Split313` the imported Palomar lemma `compSetoid_le` propagates a face label through the connected dual. This proves independence of the internal face boundaries. `Count.dim` then bounds the image dimension by $3|U|/4$. The five-vertex case in Lean bounds the degree of each neighbor of a universal vertex by $f+1$, so $2e\le8+4f$. For $f\le2$ this gives $e-f\le6$, and for $f\ge3$ use $e\le10$.

The numerical interface `TraceHyp` from the earlier note is now a theorem for all presentations. `Block313` supplies three coordinates per unit of excess using the reduced incidence form of a tetrahedral graph. These are abstract coordinates. No copy of that graph is required in the surface. The embedding is applied to the entire supported image after its dimension has been bounded. The proof of `FirstMesh.compensation` in `Charge314` uses `traceHyp` and the existing `Spine.enough` bound. A layer of rank $b$ contributes at least $48b$ beyond its area loss. The first such charge alone gives $p+286L\ge1032g+30$.

Together the trace and the first product layer give, for $g\ge1$,
$$
 36g\le167(L-3g)+7,\qquad 5L\ge16g,\qquad
 p\ge78g+30+2\lceil g/3\rceil.
$$
### 5.2 Reading the two rows of Theorem 1.3
Set $X=m+2L$, $V=p-X$. The function `Compact.Joint.rate` encodes the integer $D$ in the manuscript. The terminal reader uses the first branch only when the product layers contribute no extra volume. The two formulas below express the floor by integer division.
$$
\begin{aligned}
 B_+&=\min\{775X+1032V,751X+2305V,1947X\},\\
 D&=\begin{cases}
 \lfloor(3737X+2570L)/1280\rfloor & V=0,\\
 \lfloor(B_++514L)/256\rfloor & V>0.
 \end{cases}
\end{aligned}
$$
The proof shares the permutation across all blocks. The steps are `Compact.Terminal.endReader` for the terminal surface, `Compact.BinaryRim.terse` for overlapping caps and `Compact.Joint.universal` for the product layer. The count `Compact.Joint.pack` bounds the number of types of cost at most $k$ by $g!\,2^{k+16g+27}$.

Write $h=\lfloor\log_2g\rfloor$, $H=gh$, $S=H+g$ for positive genus. Set all three to zero at genus zero. Each row has its own exceptional set.

| Fraction at most | Record bound | Consequences for $g>0$ |
| --- | --- | --- |
| $2^{-\lfloor H/2\rfloor}$ | $H<2D+39g+6h+77$ | $S<388L$, $32(S+104g)<258p$ |
| $2^{-g}$ | $H<D+20g+\lceil g/2\rceil+3h+38$ | $S<195L$, $32(S+50g)<129p$ |

**Table 1.** Bounds outside the exceptional sets. The second row assumes positive genus and also gives both width bounds.

For the first row combine `Compact.Joint.first_row`, `Compact.Joint.genus_one` and `Final.gains`. For the second use `Final.joint_all`. The estimates above start at genus one. The different question of when counting alone beats the trace bounds has much larger sufficient thresholds. For volume and length, respectively, `Compact.Joint.above_trace` gives $h\ge512,\ h\ge1245$ in the first row and $h\ge257,\ h\ge624$ in the second.

## 6 From the boundary to an arbitrary filling
In `Boundary310`, `Border.GraphTree` is a tree decomposition of an ordinary graph. A root and the child numbers specify each address. The finite support can be completed to a finite tree by taking all prefixes and allowing empty bags. Unused ambient names can be placed in isolated singleton bags attached as leaves. The path condition forces connected occurrences across every separating edge. The declaration `GraphTree.toLayout` uses the unary coding of `Tree300` and chooses one home per vertex. At a binary cut an edge joining opposite sides must meet the cut bag.

The predicate `FinalWidth.Hard` requires $g<1700K$ for every layout of capacity $K$. The declaration `FinalWidth.shadow` therefore gives $g<1700(\operatorname{tw}G_Y+1)$. The conversion for an arbitrary binary filling needs a different argument.

**Incidence width.**

In `Projection300`, `Width.Inc` is the disjoint sum of the ambient vertex type and the tetrahedron subtype. Unused vertices are isolated. The width of a decomposition is the maximum bag size minus one. The path field imposes connectedness across every tree edge. In `Tree300`, `Width.Tree.binary` replaces arbitrary finite branching by chains of duplicate bags. The minimum `Width.incidenceWidth` is taken over the original rooted trees. The declarations `Width.available` and `Width.optimal` show that a minimizing decomposition exists. Every tetrahedron occurs since it has four vertices and all incidences are covered.

In `Side312`, `Width.Bags.narrow` keeps the smaller side of every tetrahedron at each binary cut. This constructs lists of capacity $2(k+1)$ meeting the required crossing edges. The conclusion is a layout. The lists need not form a tree decomposition.

Apply the layout bound with $K=2(k+1)$ and $k=\operatorname{tw}I(Q)\ge1$. Integrality gives $g\le3400k+3399\le6799k$, as in `FinalWidth.filling`. For width alone, `FinalWidth.typical` allows an exceptional fraction of at most $2^{-(g+1)}$. Combining this set with the history exceptions of the same size gives the second row. This argument supplies no superlinear lower bound for the volume of arbitrary chains.

The two minima in `Final.minima_and_width` need not be attained by the same history. The point is that both bounds and both width estimates hold outside one exceptional set. The definition `RouteMin.Minima` quantifies separately over the histories realizing the two costs.

## 7 Verification record
The R326 snapshot uses Lean 4.35.0-rc3 and Mathlib at revision `c55e6e786f49`. The local rebuild includes the adaptations of the author's Kuratowski and Kotzig projects from Palomar. All 1,145 local modules were compiled from source, with warnings treated as errors. Lean and nine external packages were already compiled. A separate comparison checked 9,837 dependency sources against the pinned Git trees.

The census covers 18,013 entries and 18,003 distinct names, including private and generated declarations. Ten names occur twice. We checked each occurrence through its own dependencies. The 6,220 earlier queries cover 6,210 distinct names within that census. Both checks found only `propext`, `Classical.choice`, and `Quot.sound`. Of the distinct names, 1,946 use no axioms.

The base section of the proof ledger selects 82 names from R326. To see their exact types, open `raw/statements.txt` in the snapshot. After extracting the archive, run `python3 verify_freeze.py` for the integrity check or `bash replay.sh` for a new build and audit. Certo Math 0.40.0 checks the six supplied rational certificates separately. The finite tests and the real logarithm comparisons play no role in Lean's axiom checks. Problem 10.1 remains open in this paper.

The extension in R327 has nine modules. Its audit root `AuditPL` imports `Direct327`, `Relative327`, and `JointCosts`. The 34 queries in that environment include five results from the base. A separate census checks all 74 additional declarations, including generated ones, under the same axiom policy. The two disjoint lists contain 18,077 names in total. In the combined archive the replay script in R327 builds the base before the extension. The file `check/full.json` records the source and output hashes and the axiom dependencies of each queried name.
