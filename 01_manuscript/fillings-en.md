# Filling triangulated surfaces with bounded vertex load and the cost of cutting

Juan Pablo Traverso Gianini · Preprint 1.0 · December 31, 2026

[DOI 10.5281/zenodo.25820185](https://doi.org/10.5281/zenodo.25820185) · [GitHub](https://github.com/jtraverso/surface-fillings)

Independent researcher, Santiago, Chile · [jtraverso@gmail.com](mailto:jtraverso@gmail.com) · [ORCID 0009-0003-6068-4096](https://orcid.org/0009-0003-6068-4096)

[PDF](https://github.com/jtraverso/surface-fillings/blob/main/01_manuscript/fillings-en.pdf) · [LaTeX](https://github.com/jtraverso/surface-fillings/blob/main/01_manuscript/fillings-en.tex) · Use the PDF for the original typesetting and equation numbering.

## Abstract
A cone fills a triangulated surface with one tetrahedron per triangle, but every tetrahedron meets the cone point. We prove that a closed connected surface with $m$ triangles and first Betti number $b$ over $\mathbb F_2$ bounds a binary simplicial chain of volume $O(m+b\log(2+b))$ with the prescribed boundary. An original vertex of degree $d$ meets at most $21d$ tetrahedra, and the load at each new vertex is bounded by an absolute constant. For orientable surfaces of genus $g$, a direct construction gives a triangulated handlebody with the original boundary triangulation and $O(m+g\log(2+g))$ tetrahedra. For an arbitrary binary two-cycle, we charge the logarithmic term to the sum of the positive degree excesses above six. We obtain the fillings by cutting along short cycles, changing the triangulation, and redistributing the load through dual cells. We then construct a family of orientable surfaces of genus $g$ and maximum degree nine. For all but a fraction at most $2^{-g}$ of its isomorphism types, the minimum cut length and the minimum recorded volume among routed histories both grow as $\Theta(g\log g)$ as $g$ tends to infinity. The same boundaries force incidence treewidth $\Omega(g)$ in every binary filling. Linear volume under a uniform load bound remains open.

**2020 MSC.** 57Q15, 05C10, 57K20.
**Keywords.** triangulated surfaces, simplicial fillings, vertex load, cut graphs, encoding.

## 1 Two costs of filling a surface
Subdivide each face of a tetrahedral sphere into $k^2$ small triangles by drawing parallels to its sides. No vertex meets more than six triangles. Yet coning this sphere puts all $4k^2$ tetrahedra at a single new vertex. We want to keep the linear volume of this example whenever possible and distribute the incidences while keeping every boundary triangle in place.

Let $Y$ be a finite, closed, connected simplicial surface. Write $V$ for the union of its triangles. The link of each vertex is a polygon. We identify $Y$ with its set of triangles when counting faces or taking chains. Write
$$
 m=|Y|,\qquad b=\dim_{\mathbb{F}_2}H_1(Y;\mathbb{F}_2),\qquad \varepsilon=b\bmod 2 .
$$
A filling is a set $Q$ of four-element subsets of a finite set $W$ containing a copy of $V$. The triples in an odd number of members of $Q$ must be precisely the triangles in that copy of $Y$. We write $d_Y(x)$ for the number of triangles at $x$ and $d_Q(x)$ for the number of tetrahedra there. We call $d_Q(x)$ the *load* at $x$.

**Theorem 1.1 · Prescribed boundary**

Every such $Y$ bounds a binary chain of volume $O(m+b\log(2+b))$ with load bounded by a constant times the degree of each original vertex and uniformly bounded load at new vertices. More precisely, there are an injection $\iota:V\to W$ and a filling $Q\subseteq\binom W4$ such that
$$
\begin{aligned}
 \partial Q&=\iota_\#Y \quad\text{over }\mathbb{F}_2,& |Q|&\le U(m,b),\\
 d_Q(\iota x)&\le21d_Y(x),&
 d_Q(w)&\le\max\{182,1944\varepsilon\}\quad(w\notin\iota V).
\end{aligned}
$$
We can take $W=\bigcup Q$, so $|W|\le4|Q|$.

The volume bound in Theorem 1.1 uses the following upper bounds on cut lengths.
$$
\begin{aligned}
 \lambda(a)&=\min\{53a+2,108\lceil \log_2(3a)\rceil \}\quad(a\ge1),\\
 \mathcal{B}(b)&=\sum_{i=1}^b\lambda(i),\qquad
 \mathcal D(g)=\sum_{i=1}^g\lambda(2i),\\
 U(m,b)&=164\,794m+326\,400\mathcal{B}(b)+1\,958\,400b+9396\varepsilon.
\end{aligned}\tag{1.1}
$$
In particular, the volume is linear in $m$ throughout the range $b\log(2+b)=O(m)$. For orientable $Y$ we have $b=2g$, where $g$ is the genus. The term involving $g$ matters when many handles fit into relatively few triangles.

Kowalick, Lafont, and Minemyer [1, Theorems 1 and 2] give triangulated three-manifold fillings of orientable surfaces, with linear volume at fixed genus and a uniform bound of order $m\log^2 m$. They credit Gromov with the cut-and-cone method. We use their strategy of cutting along a short nonseparating cycle and coning the resulting circles. The difficulty is that the number of triangles per remaining handle can increase after a cut. When the current area $M$ exceeds 108 times the current rank $a>0$, we insert a product layer that more than halves $M$. This keeps the short-cut estimate uniform. If volume is the only constraint, we can stop after returning to the original triangulation.

For $g>0$ put $h=\lfloor \log_2 g\rfloor $, $H=gh$ and $J(g)=g(h+4)+1-2^{h+1}$. Set all three quantities to zero at $g=0$. The term $J(g)$ accounts for the successive prices of the cuts. We use $t_i=2+\lceil \log_2\max\{1,i\}\rceil $ as a convenient upper estimate, since $\lambda(i)\le108t_i$ for $i\ge1$.

**Theorem 1.2 · Direct handlebody filling**

If $Y$ is orientable of genus $g$, it bounds a triangulated handlebody with the prescribed boundary triangulation and $O(m+g\log(2+g))$ tetrahedra. An explicit upper bound is
$$
3312m+6400\mathcal D(g)\le3312m+691\,200J(g),
$$
where the second term is zero at $g=0$.

Keep both parameters in the comparison. The square estimate in the proof of [1, Theorem 2] has order at most
$$
 (\sqrt m+1+\sqrt g\log(2+g))^2=O(m+g\log^2(2+g)).
$$
Theorem 1.2 saves one logarithm in the genus term. Since $2g=2+m/2-|V|$, the uniform bound becomes $O(m\log(2+m))$. At fixed genus both bounds are linear. The direct construction allows large vertex loads.

We use dual cells to distribute the load and a separate cap for a one-sided cut. When $b$ is odd the piecewise linear (PL) construction retains a projective-plane boundary component. The chain calculation removes it. The main theorem of Manin and Weinberger [2] provides PL fillings of bounded geometry with $O(V^{1+\delta})$ simplices for each fixed $\delta>0$, under their bordism hypotheses. Here $V$ denotes the input volume. Proposition 5.1 gives a surface construction with explicit incidence bounds and a prescribed triangulation. Their Corollary 2.4 treats homologically trivial cycles in a finite target complex.

For an arbitrary binary two-cycle $Z$ in the full simplex, put $E=\sum_x(d_Z(x)-6)_+$, where $d_Z(x)$ counts triangles incident to $x$. Corollary 5.3 gives a filling of volume $O(m+E\log(2+E))$ with new vertices allowed. In particular, the volume is linear when every degree is at most six, even if an edge belongs to more than two triangles. Our estimate concerns mod-two chains in a full simplex with additional vertices. It does not address a prescribed target space or a general bordism theory.

The complexity measure matters even within bordism theory. Manin, Tshishiku, and Weinberger [3] count handles in Morse decompositions. We count tetrahedra and their incidences. The bordism problems of Cha and Lim [4] and of Lim [5] allow an additional end carrying a constant map after changing the target group. A constant map on an end does not remove its triangles. Here every unwanted boundary triangle must cancel.

Our second question concerns the construction itself. Cut a surface along a nonseparating edge cycle and cap the resulting boundary. A later cut may run through either cap. Keeping a chronological list of all the gluing instructions can therefore be costly. We show how to recover the initial surface from one permutation and a binary word. Counting these records gives a lower bound even if we choose the most economical allowed sequence with full knowledge of the surface.

Guth, Parlier, and Young [6] count surfaces with short pants decompositions. Colin de Verdière, Hubard, and de Mesmay [7] study systolic inequalities and decompositions on triangulated surfaces. Our sample space consists of unmarked types in an explicit family of bounded degree. The cuts in a history take place on changing triangulations. The record has to recover a surface even when a new cut crosses a cap created earlier.

We call such a sequence a *routed history*. Section 2 specifies its four moves, including the rule that each strip of a new triangulation must follow its prescribed path on the old surface. Let $L$ be the sum of the cut lengths. The *recorded volume* $p$ counts the tetrahedra in the product layers and the final cone, before subdivision. Reversing a cut pairs faces that are already present.

Write $G_Y$ for the graph of vertices and edges of $Y$. For any filling $Q$, write $I(Q)$ for its bipartite vertex–tetrahedron incidence graph. Treewidth is the minimum, over tree decompositions, of the largest bag size minus one.

**Theorem 1.3 · History costs and boundary width**

For every integer $g\ge0$ there is a nonempty family $\mathcal{X}_g$ of unmarked isomorphism types of orientable triangulated surfaces of genus $g$, maximum degree nine, and $m=72g+30$ triangles. A presentation is any input table obtained from a generating pair in Section 6. Each product layer may use its own admissible atlas as in Definition 2.2.

Outside a fraction at most $2^{-g}$ of the types for $g>0$, the minimum total cut length and the minimum recorded volume over routed histories are both $\Theta(g\log g)$ as $g\to\infty$, uniformly over presentations. On these same types the boundary graph has treewidth $\Theta(g)$, and every binary filling has incidence treewidth $\Omega(g)$.

**Explicit bounds.**
Every presentation admits a single routed history satisfying
$$
 L\le\mathcal D(g),\quad p=30\ (g=0),\quad 9p+3692\le100\mathcal D(g)+3600g\ (g\ge1).
$$
For $g\ge1$, every routed history of every presentation satisfies
$$
 36g\le167(L-3g)+7,\qquad 5L\ge16g,\qquad p\ge78g+30+2\lceil g/3\rceil .
$$
In particular, $L\ge3g+1$ and $p\ge78g+32$, with no exceptions.

Write $X=m+2L$ and $V=p-X$. Thus $V\ge0$ measures the extra volume of the product layers. Define
$$
 B(X,V)=\begin{cases}
 3737X/5 & V=0,\\
 \min\{775X+1032V,751X+2305V,1947X\}&V>0.
 \end{cases}
$$
$$
D=\lfloor (B(X,V)+514L)/256\rfloor .
$$
When $V=0$, the entire history has just one block. For $V>0$, the three bounds count the same record. Each row below has a proper exceptional set of at most the stated fraction of types. Outside that set the bound holds for every routed history of every presentation.
$$
\begin{array}{lll}

\text{Range}&\text{Fraction}&\text{Lower bound}\\

g\ge0&2^{-\lfloor H/2\rfloor }&H<2D+39g+6h+77\\
g>0&2^{-g}&H<D+20g+\lceil g/2\rceil +3h+38\\

\end{array}
$$
On the same types as in the second row, every presentation and every binary filling $Q$ satisfy
$$
 g<1700(\operatorname{tw} G_Y+1),\quad
 g<3400(k+1),\quad g\le6799k,\qquad k=\operatorname{tw} I(Q).
$$
The bounds in Section 8 combine geometry and counting from genus one. The sufficient thresholds for counting alone to improve the geometric bounds are much larger. For example, in the joint row $h\ge257$ suffices for volume and $h\ge624$ for length. For $g\ge8$ the first row allows fewer exceptions. The second row gives stronger cost bounds together with a property of the boundary that survives any choice of filling. A graph with linearly many vertices can have linear treewidth. The width estimate therefore leaves open the possibility of linear volume, and the volume lower bound applies only to the histories of Section 2.

| Object | What we count | Boundary information |
| --- | --- | --- |
| History | $p$ tetrahedra before subdivision | Faces with their gluing maps |
| Relative PL construction | At most $U(m,b)+84m$ tetrahedra | Original surface and $\varepsilon$ projective ends |
| Chain over $\mathbb{F}_2$ | At most $U(m,b)$ distinct tetrahedra | Exactly the original triangles |

**Table 1.** Three stages of the construction. Theorem 1.3 bounds the cost of the first stage from below. The last two stages use different ways to restore the boundary.

Sections 2–5 prove Theorems 1.1 and 1.2. Sections 6–8 construct the family and give the first row of Theorem 1.3. Section 9 proves the joint assertion. The formalization companion maps the arguments to Lean and specifies the scope of the PL comparisons.

## 2 Cutting and changing the triangulation
At an intermediate stage write $M$ for the number of triangles and $a$ for the current rank. We keep the three corners of each face in cyclic order and pair the side occurrences. A direction bit fixes how the endpoints match. The vertex links are connected, the faces communicate across edges, and the two occurrences of an edge belong to different faces. We retain face indices throughout. Two distinct faces may have the same three vertices, as in the two-triangle sphere.

We require the underlying graph of every state to be simple. Each edge has distinct endpoints, and an ordered pair of endpoints determines at most one directed edge. Thus each triangular face has three distinct vertices, and every simple edge cycle has length at least three. These requirements concern the surface itself. The auxiliary graph obtained by suppressing vertices below may have loops or parallel edges.

The dimension of the space of two-cycles is one. Indeed, the coefficients on the two sides of any edge must agree, and one can pass from any face to any other. The boundary map from edges has rank $v-1$ by connectedness, where $v$ counts vertices. With $3M/2$ edges we obtain
$$
 a=3M/2-(v-1)-(M-1)=2+M/2-v.\tag{2.1}
$$
This calculation explains why the same rank works on orientable and nonorientable surfaces.

### 2.1 A graph with a disk complement
Choose a spanning tree in the dual graph. Glue the triangles along its edges and leave the other side occurrences free. Starting with one triangle, each tree edge attaches another triangle along one side. The result is a disk. On the original surface the unglued edges form a connected graph $G$. Its boundary walk visits every edge and every vertex. Indeed, omitting all edges at a vertex would place its entire link cycle in the dual tree. Thus $G$ has
$$
 3M/2-(M-1)=M/2+1
$$
edges and cycle rank $a$. We refer to the two directions of an edge as its darts. There are exactly $M+2$ darts before any reduction.

For $a>0$, delete leaves and suppress vertices of degree two until one vertex remains or the minimum degree is at least three. A suppression joins the two edges into one. Allow loops and parallel edges. Store the directed path of old edges, called a *row*, on each new dart. Reversing a dart reverses its row. Both operations remove one vertex and one edge, preserving the rank. At each suppression only the two paths at the removed vertex are concatenated. Consequently distinct unoriented rows have disjoint interiors, and expanding a simple circuit gives a simple circuit of the original graph.

Let $d$ count the reduced darts, $v_0$ the remaining vertices, and $w$ the sum of the directed row lengths. Then
$$
 d+2=2(v_0+a),\qquad 2a\le d\le6a,\qquad w\le M+2 .\tag{2.2}
$$
The last inequality uses each original dart at most once. For $a=1$ only a loop remains. For $a\ge2$, the inequality $3v_0\le d$ gives $v_0\le2a-2$, including the one-vertex case. We call the dual tree, reduction, and rows an atlas.

**Lemma 2.1 · A short cut**

If $0<a$ and $M\le108a$, there is a simple edge cycle of length at most $\lambda(a)$ along which cutting leaves the surface connected.

**Proof**

Any circuit of the reduced graph expands to a cycle that avoids all crossings of the chosen dual tree. The tree still connects the cut triangles. If $v_0=1$, every dart is a loop. The lightest has weight at most $w/d\le (108a+2)/(2a)\le55$. Every expanded simple cycle visits distinct vertices. By (2.1) its length is at most $M/2+2-a\le53a+2$. It remains to bound the length of one such cycle by the logarithmic term.

Suppose now that $2\le v_0\le2a-2$. Order the outgoing darts cyclically at each vertex. Upon arrival take the first or second dart after the reverse of the incoming dart. Neither move backtracks. Each move permutes the darts. Let $t=\lceil \log_2(3a)\rceil $ and $N=2^t\ge3a$. For each of the $N$ bit words start once at every dart and make the indicated moves. The walk starts at the head of the initial dart. Its weight counts only the subsequent darts. Each step visits every dart once per word. The total weight of the $Nd$ walks is $Ntw$.

We need more than $v_0d$ walks of weight at most $54t$, since there are only that many pairs of an initial dart and a final vertex. At $a=2$ we have $v_0=2$, $d=6$, $N=8$. For $a\ge3$,
$$
 3a(v_0-1)-v_0(v_0+a-1)
 =(v_0-2)(2a-2-v_0)+v_0+a-4\ge a/3 .
$$
Thus in both cases $d-v_0d/N\ge 2a+2/9$ by (2.2). As $w\le108a+2$, we obtain $Ntw<54t(Nd-v_0d)$. Fewer than $Nd-v_0d$ walks can exceed the cutoff. Two light walks therefore agree in their initial dart and final vertex. Their first different choice distinguishes them. A repeated vertex on either walk gives a circuit. Otherwise follow the two paths from their first divergence until they meet again. In either case the circuit weighs at most $108t$. Expansion preserves this weight as length.

□

### 2.2 The four moves
We give the choices explicitly because the lower bound depends on which histories we count. A cut uses a simple edge cycle of length $\ell\ge3$ whose deletion from the allowed dual crossings leaves the dual connected. Splitting a vertex of the cycle separates its link at the two incident cycle edges. Transporting the two local sides once around the cycle either preserves or interchanges them.

1. *Stop.* At rank zero cone the surface. Charge $M$ tetrahedra.
1. *Two-sided cut.* The opened surface has two boundary circles of length $\ell$. Cone each to a separate vertex. This adds $2\ell$ faces and $\ell+2$ vertices, counting the split vertices. Equation (2.1) lowers the rank by two.
1. *One-sided cut.* The single boundary has length $2\ell$. Divide its first half into three consecutive arcs of lengths $1,1,\ell-2$ and repeat the division on the opposite half. Place one inner vertex at each arc and fan the arc to that vertex. At each transition join the common endpoint to the two consecutive inner vertices by a triangle. Cone the resulting hexagon. The cap adds $2\ell+12$ faces and the operation adds $\ell+7$ vertices. The rank drops by one.
1. *Product layer.* When $0<a$ and $M>108a$, replace the triangulation by the one described below. Keep the rank and charge the volume in (2.3).

These caps recover a surface table. A split vertex has a path of incident triangles on each bank. The cap completes that path to a circle. Each old edge off the cut still has its two faces. Each bank edge gains one, and an inner edge occurs twice. Splitting vertices cannot identify distinct old edges. The two copies of a cut edge use different bank vertices. All new radial edges go to fresh centers, each bank vertex occurs once on its circle, and the six inner vertices in a one-sided cap are distinct. Hence the graph remains simple. The argument permits later cuts through any part of the new surface.

### 2.3 The physical order of the rows
The order of the sides of the disk matters. Traverse its boundary, erase the out-and-back excursions at pruned leaves, and concatenate the two successive sides at each suppressed vertex. The resulting circuit lists the $d$ row occurrences. The two occurrences of an edge may run in the same physical direction. We keep a direction for each occurrence relative to the stored row.

Here are the precise compatibility checks on an allowed contour. It must be the first-return order on the reduced rows from a boundary traversal of the atlas, with the corresponding directions. Also open the original surface along the rows, retaining all other side identifications. In this cut surface the exit corner of each segment must equal the entry corner of the next segment of the row. At every turn the last corner must equal the first corner of the next row. Corner equality here means equality after the retained identifications, even when several corners project to the same original vertex.

To see existence, orient the triangles coherently across the dual tree by starting at its root. Each pruned leaf restores a slit in the disk. Its two sides are consecutive, so identifying them joins the two corners of the next turn. At a suppression the two sides of a degree-two vertex give the two ways through its link. On each side, join the entering segment to the outgoing one in the same sector. Reversing the choice of the first side exchanges both passages. Induction gives the row and turn equalities simultaneously. Equivalently, a small regular neighborhood of the reduced graph is obtained from that of $G$ by removing terminal strips and suppressing subdivisions. Its complement is a disk. In particular the opened lower disk has each row occurrence on its boundary exactly once.

Subdivide each reduced edge into three segments using two new vertices particular to that edge. This also separates the segments of a loop. Write $x_i$ for the consecutive vertices around the resulting disk, indexed modulo $3d$. Introduce a private vertex $y_i$ for each boundary segment $[x_i,x_{i+1}]$ and one center $z$. The upper disk has triangles
$$
 [x_i,x_{i+1},y_i],\quad [x_{i+1},y_{i+1},y_i],\quad [y_i,y_{i+1},z].
$$
Pair the upper sides according to the reduced graph and their recorded directions. The two interior vertices on each reduced edge are private to that edge. Even a loop becomes a three-edge cycle. Each $y_i$ joins distinct consecutive boundary vertices, its two neighbors on a cycle of length $3d\ge6$, and $z$. Hence this move also preserves simplicity. There are $9d$ triangles and $v_0+4d+1$ vertices. Substitution in (2.1) gives rank $a$.

![Wall](wall-en.png)

**Figure 1.** One wall of a product layer. Joining its center to each boundary edge makes ten triangles. Coning each triangle to the interior point of the block gives ten tetrahedra. The opposite occurrence uses the same wall subdivision.

Identify the two cut disks with the ends of a cylinder. A row of length $w_i$ bounds a wall with $w_i$ lower edges, three upper edges and two vertical edges. Fan this polygon from its center. Cone the boundary of the cylinder to a fresh interior point. Paired walls use matching parametrizations, including the reversal of segment order whenever the gluing reverses an edge. The quotient gives a product of the original surface with an interval. Indeed, choose a common parameter on each pair of rows, linear on a common refinement. On each wall extend the prescribed boundary parametrization by coning. Extend over the two disks and the block in the same way. In the reference cylinder the identifications are then the original edge identifications at each height. This also proves compatibility at a vertex shared by several walls. The output area and charged volume are
$$
 M'=9d<M/2,\qquad P=M+9d+\sum_i(w_i+5)=M+14d+w .\tag{2.3}
$$
**Definition 2.2**

A routed history is a finite sequence of these moves ending at rank zero with the stop move. We use the side and corner rules above and allow any atlas satisfying those rules at each layer. The counts are $L=\sum\ell$, $p=M_{\mathrm{stop}}+\sum P$, and $j$, the number of one-sided cuts. The sums range over cuts and product layers, respectively.

**Proposition 2.3 · Cost of a history**

Every routed history satisfies
$$
 m+2L+12j\le p,\qquad 9p\le50(m+2L+12j).
$$
Every input admits one with $L\le\mathcal{B}(b)$.

**Proof**

For a product layer $18d+1\le M$, and (2.2) gives
$$
 50(M-9d)-9P=41M-576d-9w
 \ge32(M-18d)-18\ge14.
$$
Each layer also costs at least $M-M'$. The sum of all area decreases plus the terminal area is $m+2L+12j$, since only cuts increase area. This proves both inequalities.

If the rank is positive and $M\le108a$, use Lemma 2.1. Otherwise take a layer. Each step decreases the pair $(a,M)$ in lexicographic order. Layers preserve rank. Each cut at rank $a$ costs at most $\lambda(a)$ and lowers the rank by one or two. We pay for each positive rank at most once, giving $L\le\mathcal{B}(b)$. If $i$ cuts are two-sided, then $2i+j=b$.

□

## 3 Reversing a history
We first allow tetrahedra with specified affine pairings of their triangular faces. Faces and vertices in different tetrahedra initially have different names. A pairing identifies corners by its specified permutation. We convert this description to a simplicial complex before we estimate vertex loads.

**Lemma 3.1 · The intermediate complex**

For the history constructed in Proposition 2.3 there is a triangulated PL three-manifold with $576p$ tetrahedra. Its boundary consists of $\operatorname{sd}^2Y$ and, if $\varepsilon=1$, a triangulation of the real projective plane with 216 triangles. Here $\operatorname{sd}$ denotes barycentric subdivision. The boundary has $f=36m+216\varepsilon$ triangles.

**Proof**

At rank zero, (2.1) gives Euler characteristic two. By the classification of closed connected surfaces the terminal surface is a sphere, so its cone is a ball. The companion describes the disk argument used in the formal proof.

Reversing a product layer adds the cylinder of Section 2.3. For a two-sided cut identify the two cap disks pointwise in corresponding fan coordinates. Their closures are disjoint on the cut surface. The local models over the disk interiors are two half-balls joined across a disk. Along the rim the gluing joins two half-disk sectors along a radius, giving another half-disk transverse to the rim. The exposed triangles now carry precisely the old side identifications. In a collar of the disks this operation attaches a three-dimensional 1-handle. For orientable input the boundary orientations prescribe opposite orientations on the disks. All cuts are two-sided in that case, and the pre-subdivision construction starts with a ball and adds $b/2$ such handles. Collars are taken on the current boundary. Their projections onto a previous surface need not be disjoint.

For a one-sided cut identify opposite halves of the annular strip around the hexagon. The pairing takes a bank position to the position $\ell$ steps away, an inner vertex to the opposite inner vertex, and corresponding points of each triangle to one another. It acts freely on the strip. Small neighborhoods of paired points are disjoint, so the same half-ball and rim calculations apply. On the outer rim this restores the original surface. On the inner rim it identifies antipodal points on the boundary of the remaining hexagonal disk. The disk therefore contributes a projective plane with six face occurrences. In particular the three radii on a half-turn lead successively to the second, third, and opposite first radius. Tracking only the colors of the three radii would lose the last identification.

The earlier identifications leave these ports intact. In a cap the two occurrences of a radius already coincide along that edge. The sequence of incident face identifications witnessing this coincidence survives every later gluing. Only free faces receive new partners. Conversely the link of each exposed edge is an interval, so the two boundary occurrences determine its two ends. Thus the return has precisely the prescribed identifications even after a cut has crossed an earlier cap.

If there were $i$ two-sided and $j$ one-sided cuts, then $2i+j=b$. Pair off projective planes using the identical six-face models. These gluings take place on entire boundary components away from $Y$. Each paired point acquires a ball neighborhood. Exactly $\varepsilon$ projective components remain. None of the face pairings adds tetrahedra.

For clarity, the subdivision uses flags of face occurrences. The pairings match the full vertex orders on each paired face and never reverse an edge onto itself. In the first subdivision the four vertices of each tetrahedron have different colors, the dimensions $0,1,2,3$. Every face occurrence now embeds, although different faces may still have the same set of vertices. In the second subdivision name a vertex by a nonempty set of colors and the class of flags reached by moving only at colors outside that set. The four nested color sets of a chamber recover the order of the colors. The full set recovers its first flag. Thus no two chambers have the same vertices, and the same description for subchains identifies exactly the common subfaces. On exposed faces this is the double subdivision with the given corner identifications. We get $(4!)^2p$ tetrahedra and $(3!)^2(m+6\varepsilon)$ boundary triangles.

□

## 4 Filling the small-degree spheres
Doyle, Ellison, and Wang [8] study the maximum, over triangulated spheres with a given number of vertices, of the minimum number of tetrahedra in a filling. Here we also need to keep the load at each vertex bounded. We can afford a larger constant in the volume estimate. Their work on taut fillings [10] concerns minimum integral mass and shellable balls.

The cone point of the terminal ball can have arbitrarily high load. To remove that dependence we will fill one cell for each vertex of a different, dual decomposition. Its boundary spheres have degree at most nine. We allow ten in the next lemma so that the induction closes.

**Lemma 4.1 · Sphere filling**

A simplicial sphere with $s$ triangles and maximum degree at most ten bounds a ball with its given triangulation, load at most 155, and $N$ tetrahedra satisfying
$$
 182N+2238\le605s.
$$
**Proof**

*Choosing a contraction.*
Stop at the tetrahedral sphere. Otherwise choose, among disks on either side of a three-cycle with more than one triangle on the chosen side, one of minimum area. Such a disk exists by taking the complement of a face. The endpoints of any edge meeting the interior have exactly two common neighbors. Indeed, an additional one would give a nonfacial three-cycle through an interior vertex. That cycle lies in the disk, since any edge between two rim vertices is already on the rim. The side away from the exterior is a smaller nontrivial disk, a contradiction.

Suppose the disk has $n$ interior vertices. Euler's formula gives $2n+1$ triangles. Each rim vertex meets at least two of them. The sum of the interior degrees is at most $6n-3$. If an interior vertex has degree three, contract it to a neighbor. Otherwise let $A$ be the interior vertices of degree at most seven. If $A$ were independent, then
$$
 4|A|\le \sum_{x\in A}d(x)\le2n+1,\qquad
 8n-4|A|\le6n-3 .
$$
The first inequality counts at most one vertex of $A$ per triangle. The second counts the other vertices at degree at least eight. They require $2n+3\le4|A|\le2n+1$. Hence we may contract an edge with both degrees at most seven.

Write $u$ for the deleted endpoint and $v$ for the other. The link cycles meet at the two opposite vertices. A shared edge in the links would complete the four faces of a tetrahedron. Connectedness across edges would then force the whole sphere to be that tetrahedron. Removing the two triangles at $uv$ and joining the complementary link paths gives another sphere. Its new degree at $v$ is $d(u)+d(v)-4$, at most ten in either case. Every step removes two faces.

*Paying for repeated use of a vertex.*
In reverse order, the link of $u$ supplies a disk fan centered at $v$ over the edges of the link avoiding $v$. Coning this disk to $u$ restores its star. The fan has $d(u)-2\le5$ triangles. If the same label survives many contractions it could meet many such cones. We change its label before that happens.

Maintain counters on the active surface in the forward direction. Start them at zero. Charge each surviving vertex for the tetrahedra in the fan just reserved, and discard the counter of the vertex removed. Whenever a counter exceeds 120, place its vertex at the end of a first-in, first-out queue if it is not already there. Empty the queue before the next contraction. To serve $x$, replace it by a fresh copy with the same link. Reserve
$$
 [x,x',y,z]\qquad (yz\text{ an edge of the link of }x).
$$
The new counter is $d(x)$ and each neighbor gains two. When reconstructing, this operation cones the entire star of $x'$ to the old $x$. Each cone attaches along its disk of base triangles. The apex is fresh in the reverse construction. The triangles of a path fan can be taken consecutively, and the last triangle of a circular fan closes the cycle. In either case all contacts with the previous ball lie in the base disk or in faces shared with preceding tetrahedra of this cone.

A vertex enters the queue with counter at most 125. Only the at most ten neighbors ahead of it can increase its counter while it waits. A second visit by any of them goes behind it. Thus the old label has final load at most
$$
 125+2\cdot10+10=155 .
$$
A vertex removed directly by a contraction has at most $120+5$ incidences, and the terminal tetrahedron adds one at each remaining vertex.

Let $\Phi$ be the sum of the active counters. A renewal deletes a counter of at least 121 and adds at most $10+20$. Its net decrease of at least 91 proves termination. A contraction that reserves $q$ tetrahedra increases $\Phi$ by at most $3q$, since each tetrahedron contains the removed vertex. Let $W$ count the tetrahedra reserved by contractions and $R$ the renewals. Then
$$
 91R\le3W,\qquad W\le5(s-4)/2,\qquad
 N\le1+W+10R\le1+\frac{605}{182}(s-4).
$$
This gives the stated inequality.

□

## 5 Distributing the load and restoring the boundary
Start with the complex $A$ from Lemma 3.1. For the moment let $n$ be its number of tetrahedra and let $B$ be its boundary, with $f$ triangles. Add the cone $a*B$ with a single new vertex $a$. In the resulting complex $\widehat A$ every triangle has two cofaces. Every vertex link except possibly that of $a$ is a sphere. At a boundary vertex the cone adds a disk to the previous link disk. We will omit the dual cell of $a$. This omission allows $B$ to have more than one component.

### 5.1 One polygon per edge
Use the tetrahedra of $\widehat A$ as new vertices, which we call corners. Around an edge $e$ the incident tetrahedra form a cycle, since the link of either endpoint other than $a$ is a sphere. Triangulate the corresponding polygon $D_e$ by removing ears alternately at the two ends of a distinguished boundary edge. More explicitly, remove the first endpoint, keep the second and its new neighbor as the next pair, and exchange their roles. A corner meets at most three triangles. Make this choice once per edge, so that the two cells using the polygon agree on its diagonals.

For $x\ne a$ let $Z_x$ be the union of the polygons $D_{xy}$ over its neighbors $y$. This is the triangulated dual of the sphere $\operatorname{lk}(x)$. In the untriangulated dual each corner belongs to three polygons. Replacing the interior of each polygon by its ear triangulation leaves the surface a sphere and gives degree at most nine. There are no accidental shared diagonals. Two distinct tetrahedra incident to two different edges at $x$ share the triangle spanned by those edges, and are consecutive around each edge. The same argument shows that the common subfaces of $Z_x,Z_y$ are precisely the subfaces of $D_{xy}$ if $xy$ exists, and there are none otherwise. Indeed, for a pair of common corners sharing only $xy$ the only possible polygon containing the pair in either sphere is $D_{xy}$. For a triangle common to the two cells, its three corner labels would have to contain a common triangular face if the two supporting polygons differed. Only two tetrahedra can contain that face.

If $s_x$ counts the triangles of $Z_x$, the corners correspond to the triangles of $\operatorname{lk}(x)$. Counting either corners or incidences gives
$$
 s_x=2|\operatorname{lk}(x)_2|-4,\qquad
 \sum_{x\ne a}s_x\le 8n+6f.
$$
Indeed, a tetrahedron of the original solid contributes four nonapex incidences. Each of the $f$ tetrahedra in the added cone contributes only three. Doubling $4n+3f$ and dropping the negative terms gives the inequality.

### 5.2 Keeping the interiors apart
Fill a private copy of each $Z_x$ by Lemma 4.1. Insert a collar between this copy and the shared surface. A global ordering of corners gives a consistent triangulation of each triangular prism into three tetrahedra. For instance on $i<j<k$ use
$$
 [i,j,k,k'],\quad[i,j,j',k'],\quad[i,i',j',k'].
$$
The restriction to any edge uses only the order on that edge. A tetrahedron with private labels can therefore meet a different cell only on the common outer triangulation. The total count is at most
$$
 \left(\frac{605}{182}+3\right)\sum_{x\ne a}s_x\le\frac{1151}{182}(8n+6f)\le51n+38f.\tag{5.1}
$$
A private label receives at most $155+3\cdot9=182$ incidences. A shared corner belongs to at most four cells and receives at most $4\cdot27=108$.

Over $\mathbb{F}_2$, the polygons $D_{xy}$ with $x,y\ne a$ cancel in pairs. Only $D_x=D_{ax}$ remains for each vertex $x$ of $B$. For $s\in B$ write $t_s$ for the corner labeled by $a*s$, and for an edge $e$ of $B$ write $e^*$ for the pair of corners associated with its two incident triangles. Use disjoint labels for primal vertices and corners. The following three families close the gap between the dual and primal surfaces. The symbol $*$ denotes the join.

| Tetrahedra | Count | Boundary over $\mathbb{F}_2$ |
| --- | --- | --- |
| $x*\tau,\ \tau\in D_x$ | $3f-2\vert V(B)\vert $ | $D+J$ |
| $e*e^*,\ e\in B_1$ | $3f/2$ | $J+K$ |
| $s*t_s,\ s\in B$ | $f$ | $K+B$ |

**Table 2.** Return to the primal boundary. Here $D=\sum_xD_x$, $J=\sum_{x\in e}x*e^*$, and $K=\sum_{e\subset s}e*t_s$, summing over incidences.

Indeed the boundary edges of $D_x$ are precisely the $e^*$ for $e$ incident to $x$. This gives the first line. Deleting a corner or a primal vertex gives the two terms in each succeeding line. Summing with the core leaves $B$. The count in the first line uses $d_B(x)-2$ triangles per polygon. Thus the combined volume is at most $51n+87f/2$. Each original vertex meets at most
$$
 (d_B(x)-2)+d_B(x)+d_B(x)\le3d_B(x)
$$
return tetrahedra. A shared corner gains at most $9+3+1=13$ more incidences, so its load stays below 182.

### 5.3 The chain with the prescribed triangles

**Proof of Theorem 1.1**

Set $n=576p$ and $f=36m+216\varepsilon$ in the last estimate. If a projective component remains, send all its vertices to a single new label and fix the other labels. Send a simplex with a repeated image to zero. This map commutes with boundary. In the only case where a degenerate tetrahedron has nondegenerate faces, those two faces have identical images and cancel. The new label receives at most $3\cdot3\cdot216\varepsilon$ incidences by the bound on the old boundary. The resulting chain $Q_0$ has boundary $\operatorname{sd}^2Y$.

It remains to restore each original triangle. For $s=[u,v,w]$ use its face center $z_s$ and one midpoint $m_e$ shared across each edge $e$. Put
$$
 T(s)=[z_s,u,v,w]+\sum_{e=xy\subset s}[z_s,x,y,m_e].
$$
The faces $[z_s,x,y]$ cancel in this formula. The three remaining faces $[x,y,m_e]$ cancel with the corresponding faces of the neighboring triangles. The six small triangles at $z_s$ form $\operatorname{sd} s$. Summation over any closed triangular surface $S$ gives
$$
 \partial T(S)=S+\operatorname{sd} S,\qquad |T(S)|\le4|S|.
$$
Consequently $Q=Q_0+T(\operatorname{sd} Y)+T(Y)$ has boundary $Y$. We use the same labels for vertices that persist during subdivision. A vertex incident to $d$ initial triangles has successive degrees $d,2d,4d$. Its three contributions are
$$
 d_Q(x)\le 3d+3(2d)+3(4d)=21d .
$$
A vertex introduced in the first subdivision has degree $a'\le6$ there and load at most $a'+3a'+6a'\le60$. At birth an edge midpoint has degree four and a face center has degree six. Only a center from the first subdivision can reach degree twelve in the second. A vertex first introduced in the second subdivision has degree $c\le6$ and load at most $c+3c\le24$. The private labels of the core are untouched.

The two corrections use at most $28m$ tetrahedra. By Proposition 2.3 and $j\le b$,
$$
\begin{aligned}
 |Q|&\le 51\cdot576p+\tfrac{87}{2}(36m+216\varepsilon)+28m\\
    &=29\,376p+1594m+9396\varepsilon\\
    &\le163\,200(m+2\mathcal{B}(b)+12b)+1594m+9396\varepsilon=U(m,b).
\end{aligned}
$$
Delete unused labels. Every original label occurs in a boundary triangle and therefore survives.

□

### 5.4 A relative PL version

**Proposition 5.1 · Separate boundary layers**

There is also a relative PL construction with at most $U(m,b)+84m$ tetrahedra. It exposes the given triangles and preserves the $216\varepsilon$ additional triangles of the projective component. If $K_B$ is the larger maximum triangle degree on $Y$ and that additional component, with zero for an absent component, the load is at most $\max\{182,20K_B\}$. The exterior copy of $x\in V$ has load at most $5d_Y(x)$.

**Proof**

We explain the PL comparisons since a boundary identity over $\mathbb{F}_2$ alone supplies none of them. A polygon triangulated by ears maps to the cone over its boundary relative to that boundary. Likewise a ball assembled by the disk attachments of Lemma 4.1 maps to the cone on its boundary by a PL map fixing the boundary. One may start with any PL identification of the balls and extend the correcting map on their boundary radially. Choose the maps on shared polygons first and extend over the balls. Each private collar supplies the outer half of the corresponding cone. This identifies the core with the union of maximal flags
$$
 \{x\}\subset e\subset s\subset t,\qquad x\ne a,
$$
of $\widehat A$. Specifically, split the segment between successive corner labels $t,t'$ at their common triangle $s$. These subdivisions agree on intersections because $s$ determines the pair. Each $D_x$ maps onto the panel of flags beginning with the edge $ax$ on the interface.

In barycentric coordinates on $B$ a panel for $x$ is the locus where the $x$-coordinate is maximal. Indeed, in a triangle order the coordinates $v_1\ge v_2\ge v_3$. The coefficients of the flag of its successive initial faces are $v_1-v_2,2(v_2-v_3),3v_3$. This description includes ties. The joins in Table 2 therefore parametrize a product. At height $t$ send a convex combination of the lower point $l$ and the upper point with coordinates $v$ to
$$
 ((1-t)l+tv,t),\qquad \operatorname{supp}(l)\subseteq\arg\max_i v_i .
$$
To invert at $(w,t)$, $0<t<1$, choose $c$ with $\sum_i\min(w_i,c)=t$ and set
$$
 tv_i=\min(w_i,c),\qquad (1-t)l_i=w_i-tv_i .
$$
The sum is continuous and strictly increasing up to its maximum value one. The support condition forces exactly this truncation, since the excess can sit only on the largest upper coordinates. At heights zero and one only one factor contributes. The formulas are affine on a common finite refinement obtained by ordering the coordinates and fixing the active set. The interface with the core is exactly the upper end. This gives the marked flag model with its return collar.

Keep the projective end as it stands. On the original component attach two layers of triangular prisms to pass from $\operatorname{sd}^2Y$ to $\operatorname{sd} Y$ and then to $Y$. A prism has one lower triangle, six upper triangles, and three triangles on each of its three walls. On a wall use the triangle joining the lower edge to the upper midpoint and the two triangles at the vertical edges. This rule agrees from either side. Cone the 16 triangles to a private center. The layers are products and can be absorbed into the existing collar by piecewise linear rescaling. The comparison carries the marked boundary as a set.

The prisms cost $16(6m+m)=112m$ in place of the $28m$ in the chain calculation. Each old corner receives five incidences on the lower surface of a prism and four on the upper one. Thus the three copies of a vertex of initial degree $d$ receive at most $5d,\ 10d+4d,\ 12d+8d$, respectively. A new edge midpoint on the upper side belongs to two small triangles and three wall triangles per incident prism. A new face center belongs to six small triangles in its unique prism. Thus even the bound of six per incident prism suffices. A vertex born in $\operatorname{sd} Y$ has degree at most six there, and its copy in $\operatorname{sd}^2Y$ has degree at most twelve. It meets at most six prisms per layer. Its intermediate copy therefore receives at most $6(6+5)$ incidences, and the copy at the core receives at most $3\cdot12+4\cdot6$. A vertex born in $\operatorname{sd}^2Y$ receives at most $3\cdot6+6\cdot2$. With the previous load bounds and 16 at each prism center this gives the result.

□

### 5.5 Two consequences of the construction

**Proof of Theorem 1.2**

Every simple closed curve on the orientable surface has two sides. Orientation extends across both capping disks and through each product layer. Thus $j=0$. By Lemma 3.1, reversing the cuts adds $g$ handles to a ball, and the resulting triangulation has boundary $\operatorname{sd}^2Y$. The orientable boundary fixes a compatible orientation on the punctured sphere and the annulus of each handle. A twisted attachment would reverse this orientation around a curve crossing its annulus once. Thus the ball with its $g$ handles is the orientable handlebody of genus $g$. Attach the two prism layers just described directly to that boundary. Use fresh labels on each new level and one distinct cone point in each prism. Adjacent prisms agree on their common wall and otherwise intersect only in the subfaces over their common base. The attachment is a collar, so it preserves the handlebody and exposes exactly $Y$.

The cuts occur at ranks $2g,2g-2,\ldots,2$. For $g>0$, count the summands exceeding each integer from zero through $h$. This gives
$$
 \sum_{i=1}^g\lceil \log_2 i\rceil
 =\sum_{j=0}^{h}(g-2^j)=g(h+1)+1-2^{h+1}\le gh.
$$
Since $t_{2i}=3+\lceil \log_2 i\rceil $, the cut length is at most $\mathcal D(g)\le108J(g)$, also when $g=0$. Proposition 2.3 now gives
$$
 576p+112m\le3200(m+2L)+112m=3312m+6400L.
$$
For $g\ge1$ the last cut has rank two. Its price is $\lambda(2)=108$, whereas the dyadic sum charges $108t_2=324$. Keeping the smaller price for this cut alone gives $\mathcal D(g)+216\le108J(g)$. Thus one can subtract $1\,382\,400$ from the rightmost bound in Theorem 1.2 whenever the genus is positive.

The load bound requires the separate redistribution in Proposition 5.1.

□

**Transport across the glued faces.**

There is a way to read the orientation directly from the face pairings. A coherent orientation assigns each tetrahedral chamber $C$ a sign $w_C$ relative to its vertex order. On crossing a paired face from $C$ to $D$, the sign needed to match the induced face orientations with opposite signs is $w_Cw_D$. Along a walk from $C$ to $E$ these factors multiply to $w_Cw_E$, since every intermediate sign occurs twice.

This calculation also describes the quotient at an edge or a vertex, where several faces may meet. Take two copies of each chamber, labeled by $s=\pm1$, and multiply the label by the crossing sign at each gluing. The new label $w_Cs$ agrees across every paired face. Relabeling a second time recovers the original label. Both relabelings are continuous on each copy and descend to the quotients. Thus the lifted gluing is the product of the solid with a two-point space, even over points with several representatives.

**Remark 5.2 · Which volume to use**

Theorem 1.2 spends $576p+112m$ tetrahedra and keeps the handlebody type. Proposition 5.1 also controls the load by replacing the stars before adding the outer collar. The binary chain in Theorem 1.1 uses a cheaper return and is only required to have the correct boundary over $\mathbb{F}_2$.

**Corollary 5.3 · Binary two-cycles**

Let $Z$ consist of $m$ distinct triples on a finite vertex set, with every pair occurring an even number of times. Write
$$
 E=\sum_x(d_Z(x)-6)_+,\qquad r=\lfloor m/2\rfloor ,\qquad e=\lfloor E/6\rfloor ,
$$
where $u_+=\max\{u,0\}$. With new vertices allowed, $Z$ bounds a binary chain $Q$ of volume $O(m+E\log(2+E))$. Each original vertex $x$ has load at most $45d_Z(x)$, and each new vertex has load at most $1944$. One may take
$$
 |Q|\le988\,768m+
 \min\left\{\begin{aligned}
 &1\,967\,796r+326\,400\mathcal{B}(r),\\
 &30\,192\,000r+326\,400\mathcal{B}(e)
 \end{aligned}\right\}.\tag{5.2}
$$
**Proof**

The empty chain handles $m=0$. Otherwise pair the occurrences of each side and identify paired sides respecting the vertex labels. At each vertex the small arcs across the corners join in circles, since each endpoint has a unique mate. Give each circle its own vertex. The resulting components are closed surfaces, possibly with parallel edges. The three original labels of each face are distinct.

Subdivide once, giving distinct names to the resolved vertices, paired edges and triangles. The small triangles are flags consisting of a vertex, an incident edge and an incident triangle containing that edge. Their three kinds of links are subdivided corner circles, four-cycles and six-cycles. Each flag occurs once, so the components are simplicial.

*Two bounds on the ranks.*
Let component $i$ contain $m_i$ original triangles. A triangle and its mate across a side lie in the same component. They are distinct triples sharing that side, so they use four different labels. Resolving vertices never identifies different labels. With at least four vertices before subdivision, Euler's formula gives $b_i\le m_i/2-2$ and hence $\sum_i(b_i+2)\le r$.

For the second bound let $f_i=6m_i$ and let $v_i$ count vertices after subdivision. Give the three corners of each flag weights $1,2,3$ at the original vertex, face center and edge midpoint, respectively. A center meets six flags and a midpoint meets four. Each therefore receives weight twelve. Let $a_i(x)$ count flags at all copies of the old label $x$ in this component, and put $D_i=\sum_x(a_i(x)-12)_+$. Giving each resolved copy an allowance of twelve can only reduce the excess charged to its label. Hence
$$
 6f_i\le12v_i+D_i,\qquad f_i+4=2v_i+2b_i .
$$
Eliminating $v_i$ gives $12(b_i-2)_+\le D_i$. Each original incidence contributes two flags. Since $\sum_i(u_i-12)_+\le(\sum_i u_i-12)_+$ for nonnegative $u_i$, we obtain
$$
 12\sum_i(b_i-2)_+\le \sum_i D_i
 \le\sum_x(2d_Z(x)-12)_+=2E .
$$
Thus $\sum_i(b_i-2)_+\le e$. The subtraction of two is essential when many components have small positive rank.

*Adding the component costs.*
Because $\lambda(i)$ is nondecreasing, the partial sum $\mathcal{B}$ is superadditive. Put $A(b)=326\,400\mathcal{B}(b)+1\,958\,400b+9396(b\bmod 2)$. We have
$$
 A(b)-326\,400\mathcal{B}((b-2)_+)\le30\,192\,000(b+2).
$$
For $0\le b\le19$, divide the left side by $b+2$ and substitute the two remaining terms $\lambda(b),\lambda(b-1)$, omitting nonpositive indices. The maximum occurs at $b=12$, where $638+585=1223$ gives equality. For $b\ge20$ put $v=\lfloor b/4\rfloor \ge5$. Induction gives $2v+2\le2^v$, so $2b\le8v+6\le2^{v+2}$. Both summands are at most $108t_b\le108(v+3)$. Hence the left side is at most
$$
 326\,400(54b+648)+1\,958\,400b+9396\le30\,192\,000(b+2).
$$
*Restoring the original triangles.*
Apply Theorem 1.1 to each component with private auxiliary vertices. Send each resolved copy to its original label, keeping the center and midpoint names distinct. In the simplicial pushforward we discard degenerate tetrahedra and cancel repetitions. For each original triangle add the four tetrahedra $T(s)$ from Section 5, using the midpoint of its matched pair at each side. The two occurrences of a pair cancel the corresponding correction face. This restores precisely $Z$.

The total volume is at most $988\,768m+\sum_i A(b_i)$, including the $4m$ correction tetrahedra. For the first bound use $b_i\bmod 2\le b_i$ and $\sum_i b_i\le r$. For the second, sum the preceding inequality using $\sum_i(b_i+2)\le r$ and $\sum_i(b_i-2)_+\le e$.
Substitution gives (5.2). At $x$ the resolved copies cost at most $42d_Z(x)$ (two flags per incidence, each charged at most $21$ by Theorem 1.1), and the corrections cost at most $3d_Z(x)$. A midpoint costs at most $21\cdot4+2$, a center at most $21\cdot6+4$, and the private vertices retain their individual bounds.

□

If $Et_E\le Cm$ for a nonnegative integer $C$, then $\mathcal{B}(e)\le18Et_E$, and (5.2) gives
$$
 |Q|\le(16\,084\,768+5\,875\,200C)m .
$$
For maximum degree six we can take $C=0$. With bounded maximum degree it also suffices that only $O(m/\log(2+m))$ vertices have degree greater than six, since $E\le3m$ implies $t_E=O(\log(2+m))$.

## 6 A family that remembers a cubic graph
To count surfaces without vertex names we need a way to recognize the data that distinguish them. We use degree nine to locate particular vertices and common neighbors to read a graph. Throughout this section $g\ge0$ and $n=2g+1$.

**Lemma 6.1**

There is a family $\mathcal{X}_g$ as in Theorem 1.3 with
$$
g^{2g}\le|\mathcal{X}_g|(4g+2)^3\,2^{5g+1}\qquad(g>0).\tag{6.1}
$$
**Proof**

Use the alphabet $\{\ast\}\cup(\{0,1\}\times[g])$. Fix an $n$-cycle $v$ and start with the identity permutation $p_0$. Given two permutations $\sigma,\tau$ of $[g]$, at step $j$ put $x=(0,\sigma(j))$ and $y=(1,\tau(j))$. Multiply $p_{j-1}$ on the right by a three-cycle on $\ast,x,y$, choosing the direction to keep $vp_j$ cyclic. Indeed, swapping $\ast,x$ splits the cycle of $vp_{j-1}$ in two. Swap $y$ with whichever of $\ast,x$ belongs to the other cycle. The product of the two swaps is a three-cycle. In $p_{j-1}$ the two new symbols are fixed, so this operation inserts them both into the cycle of $\ast$. Fix a rule for the choice.

The first two symbols after $\ast$ in the final permutation give the last inserted pair in one of its two possible orders. Their first coordinates identify the entries of $\sigma$ and $\tau$. The order after $\ast$ tells us which three-cycle to invert. We recover $p_{g-1}$ and repeat until both lists are known. Thus the $(g!)^2$ inputs yield distinct $p_g$, and $v,u=vp_g,v^{-1}u$ are all cycles.

Use two copies of the alphabet and the three matchings $s_0=1,s_1=v,s_2=u$ between them. Subdivide each matching edge once, using a private midpoint. Call the original $2n$ vertices nodes. There are $5n$ vertices and $12n$ directed edge occurrences after subdivision. Traverse each midpoint straight through. At the nodes rotate the colors in opposite cyclic orders on the two parts. Choose the orders so that a departure of color $c$ from the first part returns after four steps to a departure of that color by
$$
 s_{c+2}^{-1}s_c\in\{u^{-1},v,v^{-1}u\},
$$
with indices modulo three. Each permutation is cyclic, so the successor $\pi$ on directed edges has three orbits, each of length $4n$.

For every directed edge $i$, with origin $o_i$, introduce a private vertex $t_i$. Use the two triangles
$$
 [o_i,o_{\pi i},t_i],\qquad [t_i,o_{\pi i},t_{\pi i}].
$$
Cap each cycle of private vertices by the alternating ear triangulation from Section 5. The old edges pair by reversal, and the side at each transition meets the next pair of triangles. The link at an old vertex runs around its cyclic order. At $t_i$ the path in the band joins the two neighbors on the private cycle and the disk closes it. The old graph is connected because $v$ is cyclic. These checks give a closed connected surface. The displayed orders cancel the oriented old edges and all internal band edges. Orient the disks to cancel the private cycles, giving an orientation of the whole surface.

There are $17n$ vertices and
$$
 24n+3(4n-2)=36n-6=72g+30
$$
triangles. Equation (2.1) gives $b=2g$. Each old vertex of graph degree $k$ belongs to $3k$ triangles. Each private vertex belongs to three band triangles and at most three disk triangles. The nodes are therefore exactly the degree-nine vertices. Two distinct nodes had an edge between them in the cubic graph precisely when they have a common neighbor in the surface. A private vertex touches at most one node, and a midpoint records the two ends of its matching edge.

Let $\mathcal{X}_g$ consist of the resulting simplicial isomorphism types. At $g=0$ the construction gives one type. Suppose $g>0$. The three neighbors of each node in the cubic graph are distinct because $v,u,v^{-1}u$ are cycles of length $n>1$. To count presentations of a single type, fix a reference presentation and transport the cubic graph of any other presentation to it by an isomorphism. We need to recover the colors even though the isomorphism may forget them.

In the reference graph, colors zero and one form a Hamiltonian cycle $C$, since following one matching and returning on the other applies the cycle $v$ or $v^{-1}$. Call the remaining edges chords. Let $M$ be the image of the other presentation's color-two matching. Store the following data.

1. The ordered images of the two nodes labeled $\ast$, first part first.
1. The mate in $M$ of one fixed reference node (at most $4g+2$ choices).
1. One bit for each of the $n$ reference chords, indicating membership in $M$.

To recover $M$, start at the reference node of the second item and walk around $C$. At each subsequent node we know whether the incoming edge belongs to $M$. We also know the bit of its chord. Exactly one of these two edges and the outgoing edge belongs to $M$, so the walk determines every edge of $M$.

The complement of $M$ is itself a Hamiltonian cycle. Its first edge and direction are specified by the ordered pair in the first item. Alternating colors zero and one along this cycle recovers the two parts and all node labels, because the permutation $v$ is fixed. Reading $M$ now gives $u$, hence $p_g=v^{-1}u$ and both input permutations. Each type therefore has at most $(4g+2)^3 2^{2g+1}$ presentations arising from the generating pairs. Finally
$$
\frac{g^g}{g!}\le\exp(g),\qquad
 \frac{g^{2g}}{(g!)^2}\le\exp(2g)\le 2^{3g}.
$$
The first inequality retains a single term of the exponential series. Counting the $(g!)^2$ pairs gives (6.1).

□

Take any generating pair for the type and its ordered input table. Every routed history from this input is two-sided. An orientation of the surface gives a continuous choice of side along an oriented cycle. It extends over the two caps, and a change of triangulation carries it across the product. Thus $j=0$ and there are exactly $g$ cuts. In particular the number of cuts contains no information about which input we chose.

## 7 Reading a history backward
We store the oriented turn $\rho$ and the mate involution $\alpha$ on numbered side occurrences. The cycles of $\rho$ give the faces. To recover the vertices, take one corner at the start of each oriented side $i$ and identify it with the corner at the start of $\rho\alpha i$. These are precisely the identifications across edges. They generate all the identifications at a vertex because its link is connected. Thus the record determines the input type. We fix enumerations of finite sets throughout. We need a unique answer only on records that arise from a history.

Throughout this section we consider the orientable histories in Theorem 1.3. Orient the initial surface, extend the orientation across both caps of each two-sided cut, and transport it across each product layer. Let $s(i)$ indicate whether we reverse the turn on the face of side $i$, and let $a(i)$ be its direction bit in the original table. The oriented faces traverse their common edge in opposite directions, so
$$
 a(i)\oplus a(\alpha i)=s(i)\oplus s(\alpha i).\tag{7.1}
$$
By (7.1), any two choices of the face signs differ by a constant on the connected dual graph. The signs compare two turn conventions, so we can omit them if we work directly with $\rho$. We will need the original turn only at the output of a product layer, where one bit recovers it.

### 7.1 A terminal record

**Lemma 7.1**

A rank-zero terminal table with $M$ triangles has a record using $E_0(M)=\lceil 29M/10\rceil +1$ bits when $M$ is given.

**Proof**

The surviving graph of Section 2 is a tree. Orient the faces consistently across the dual tree. Write $\rho$ for the resulting turn, $f$ or $f^{-1}$ on each face. Keep the positions on both sides of every tree edge in the tour of the disk. The next position from $i$ is
$$
 \pi i=\begin{cases}
 \rho i & \text{on the surviving graph},\\
 \rho\alpha i & \text{on the dual tree}.
 \end{cases}
$$
Starting with the individual face cycles, each dual tree edge splices two different cycles. Hence $\pi$ is a single cycle on $3M$ positions.

Within each tree the pairs of positions are noncrossing. For an edge of the primal tree color the vertices on its two sides with different bits. Read the bit at the starting vertex of each side. It changes only when traversing the selected edge. Across the dual tree an oriented crossing followed by the turn keeps that vertex fixed. The two appearances of every other primal edge have the same bit. They cannot interleave those of the selected edge. For a dual edge use the two face colors obtained by deleting that edge from the dual tree. The same argument applies.

*Recognizing a closing without reading another bit.*
Number the positions from zero in the order of $\pi$. Let $\sigma$ exchange the dual pairs and fix the primal positions. By construction, $\rho=\pi\sigma$, and every orbit of $\rho$ has length three. Call the first occurrence of a dual pair its opening and the second its closing.

Suppose $i$ closes the opening $a<i$. Then $b=\rho i=a+1$ is less than $i$ because $\rho$ has no fixed points. Noncrossing gives $a<\sigma b<i$. Thus $c=\rho b=\sigma b+1\le i$. Equality would give an orbit of length two, so $c<i$. Also, $\rho c=i$ gives $\sigma c=i-1$. Both steps $b\mapsto c\mapsto i$ can therefore be read entirely from positions already resolved.

Conversely, on reaching $i$, look for two known steps ending at $i$. Use only pairs with both ends before $i$ and fixed positions already read. If we find $b\mapsto c\mapsto i$, the identity $\rho^3=1$ forces $\rho i=b$, hence $\sigma i=\pi^{-1}b$. To declare a closing we require $\pi^{-1}b<i$. The preceding paragraph shows that this test detects every closing. Injectivity of $\rho$ rules out conflicting answers.

There are $M-1$ dual closings. At each of the remaining $2M+1$ positions we read one bit distinguishing a dual opening from a primal position. At each of the $M+2$ primal positions we read one more bit for opening or closing. Recover the primal matching by closing the most recent unmatched opening. The tour permutation and the dual pairs already give $\rho$. This separate encoding costs
$$
 (2M+1)+(M+2)=3M+3 .
$$
*Counting the records together.*
We can save bits by exploiting the order of the primal openings. Start the tour at any primal position. Such a position exists since there are $M+2$ of them. Write $D,X$ for a dual opening and closing, and $O,C$ for a primal opening and closing. The first letter is $O$. The word determines the two matchings by noncrossing and hence the table up to relabeling. We count the possible words and use their index as the record.

Three local restrictions matter. The letters $OC$ cannot be consecutive. They would be paired, yet the turn at a primal position stays in the same triangle. Two sides of that triangle cannot be paired, since its three vertices are distinct. Next, $DX$ is impossible. For a closing at $i$, the preceding position $i-1=\sigma c$ has mate $c<i$, so it cannot be a dual opening. Finally, in $DOX$ the middle position is fixed by $\sigma$, giving $c=i-1$ and $\sigma b=i-2$. Since $b<i$ and $b\ne c$, we have $b\le i-2$. This rules out a dual opening at $i-2$.

Assign a prefix state $B$ if it ends in $D$, state $F$ if it ends in $DO$, and state $A$ otherwise. Give the states potentials
$$
 u_A=780,\quad u_B=724,\quad u_F=571.
$$
Give $X,D,O,C$ weights $780,390,209,209$, respectively. If $X$ occurs next in any completion, the closing test forces $X$ in every completion. This transition goes from $A$ to $A$. Otherwise, the sum of the letter weights times the new potentials is at most 780 times the current potential, as the following three rows show.
$$
\begin{array}{ll}
 A &390u_B+418u_A=780u_A,\\
 B &390u_B+209u_F+209u_A=780u_B-1,\\
 F &390u_B+209u_A=780u_F.
\end{array}
$$
Every complete word ends in state $A$, since the opening in a final $D$ or $DO$ would have no dual closing. Define the weight of a prefix as the product of its letter weights. Sum this weight times the current potential over all distinct prefixes of each length. After the first letter this sum is $209u_A$. Each subsequent step multiplies it by at most 780. At length $3M$ each word has $M-1$ letters of each dual kind and $M+2$ primal letters. Canceling $u_A$ gives the following bound on the number $N_M$ of words.
$$
 N_M(780\cdot390)^{M-1}209^{M+2}\le209\cdot780^{3M-1},
 \qquad N_M\le\frac{390}{209}\left(\frac{1560}{209}\right)^M.
$$
Since $1560^{10}<2^{29}\cdot209^{10}$ and $390<2\cdot209$, the claimed number of bits suffices. For every $M\ge20$ it is strictly less than $3M$.

□

### 7.2 Overlapping caps
Consider $k$ successive two-sided cuts ending at a record of $M$ triangles. Write $r$ for the number of triangles added during this run. Each cut contributes at least six, so $6k\le r\le M$. The old faces survive, though their corners may split and their mates may change. In a new fan triangle call its boundary side $x$ the rim. Its radial sides are $\rho x,\rho^2x$.

**Lemma 7.2**

Given the final record and $k,r$, we can specify the input record by a permutation of $k$ positions and
$$
 B_* = \lfloor 9M/512\rfloor +1+15k+r
$$
bits.

**Proof**

First suppose we know the set of rim positions. For each cut choose one pair of corresponding rims as a seed. Store the unordered pair of side positions, putting the smaller index first. Later cuts preserve the positions of earlier triangles. The two fans of a cut use separate triangles, so the seeds identify $2k$ distinct rims.

Let $P(x)$ ask for the rim across the paired fan and $E(x)$ for the exit obtained by following the current mate across intervening rims. The following are rules for finite derivations. In the last line the intermediate $i,j$ range over positions.
$$
\begin{aligned}
 \alpha x\text{ off the rims}&\ \Longrightarrow\ E(x)=\alpha x,\\
 \alpha x\text{ on a rim},\ P(\alpha x)=y,\ E(y)=z
   &\ \Longrightarrow\ E(x)=z,\\
 x\text{ in a unique seed with }y &\ \Longrightarrow\ P(x)=y,\\
 x\text{ unseeded},\ E(\rho^2x)=\rho i,\ P(i)=j,\ E(\rho^2j)=\rho y
   &\ \Longrightarrow\ P(x)=y .
\end{aligned}
$$
Two finite derivations of the same query have the same answer. Induct on the first derivation. Its initial test forces the rule of the second. For the last rule the first exit fixes $i$ by injectivity of $\rho$, then the paired query fixes $j$, and the final exit fixes $y$.

Why does the last rule follow both banks correctly? In the raw numbering $f$, let $i$ precede $x$ on the first fan, and let $j,y$ be their partners. At insertion the radial pairs are $\alpha(f^2x)=fi$ and $\alpha(fj)=f^2y$. The sign is constant around each fan, since adjacent sectors traverse the shared radius oppositely. The two fans have opposite signs, since corresponding rims have the same local numbering and the oriented banks of the cut run in opposite directions. If $\rho=f$ on the first fan, then $\rho=f^{-1}$ on the second, giving exactly the displayed rule. If the two signs are exchanged, interchange $x,i$ and $y,j$ and use the involution $\alpha$. The same rule now walks around the cycle in reverse. Starting at the seed, either walk reaches every rim. Each displaced old mate is recovered by entering a rim, crossing to its partner, and leaving through the mate there.

For several insertions restore the most recent pair first in this existence argument. Replace each earlier crossing by the corresponding path, stopping at the intended position even if it is an earlier rim. Concatenate the paths whenever the earlier derivation continues through that rim. Induction on the number of insertions gives the same old exits, and hence the old record by restriction to the old positions. Chronology proves existence of these paths. The four rules use only the final record and the stored data.

Indeed, the orientation before the cuts extends across each pair of fans. Its extension agrees with the supplied orientation up to one global reversal. Restricting $\rho$ to the old faces therefore gives a coherent turn for the restored mates, even when these faces were no longer neighbors in the supplied table.

*One binary decision per additional rim.* Fix the seeds and consider the family of possible sets of $r$ rims. A position is common if it is a rim in every member. Consider a position $z$ for which every member satisfies one of the two alternatives
$$
 z\text{ is a rim},\qquad z=\rho i\text{ for a rim }i.
$$
They are mutually exclusive, since a rim and its radial side cannot both be rims. If both alternatives occur in the family, split it accordingly. Each child gains a common rim, either $z$ or $\rho^{-1}z$. Neither was common before the split.

We claim that when no such split is possible, the family contains at most one set. We must check this even if the paths in different members might cross different seams. Compare a query that has a finite derivation in every member. For a paired query require that its input be common. For an exit query require that in each member its answer be $\rho i$ for some rim $i$ of that member. We show by induction on one derivation that the paired answer is a common rim and the exit answer is the turn of a common rim, respectively.

For an exit from $x$, take $z=\alpha x$. Each member either jumps at a rim or stops at the prescribed kind of answer. Since no split is possible, all make the same decision. A stop proves the claim immediately. For a jump the paired query starts at a common rim and has a common answer by induction. The remaining exit therefore starts at the same position everywhere and has the original target condition. For a paired query the seed case is fixed. Otherwise the exit from $\rho^2 x$ reaches the turn of the next rim in each member, by the fan walk above. Induction identifies the common next rim $i$, then its common partner $j$, and finally the common rim $y$ from the exit at $\rho^2j$. All these comparisons use shorter subderivations.

Thus the common rims contain the seeds and are closed under the fan successor in each member. They exhaust every fan. The members coincide, proving the claim. Starting with $2k$ common rims leaves at most $r-2k$ binary decisions on any branch. The number of initial records per seed set is therefore at most $2^{r-2k}$. This counts a finite family without requiring an efficient search for a splitting position.

There are $N=\binom{3M}2$ candidate seed pairs. Use $\binom Nk\le (3M)^{2k}/(2^k k!)$ and square $(3M/512)^k\le k!\exp(3M/512)$. Since $512^2/2=2^{17}$, this gives
$$
 \binom Nk 2^{r-2k}\le 2^{17k}\exp(6M/512)\, k!\,2^{r-2k}
 \le k!\,2^{B_*}.
$$
Here $\exp(2)<8$. The permutation and bits index the possibilities in a fixed order.

□

### 7.3 Reading a product layer

**Lemma 7.3**

Given the output record, input area $M$ and directed row length $w$ of a product layer of even rank at least two, the reader can recover an input record with
$$
\begin{aligned}
 E_1(M,w)&=29+\lfloor M/256\rfloor +\min\{r_0,r_1,r_2\},\\
 r_0&=\lfloor 744M/256\rfloor +9w,\qquad r_1=3M+4w,\\
 r_2&=\lfloor 923M/256\rfloor +3\lfloor (M-109)/18\rfloor
\end{aligned}
$$
bits. One rule works for every admissible atlas.

**Proof**

Use the tour from Lemma 7.1 on all $N=3M$ input positions. There are three kinds of pairs. A pair belongs to the dual tree, to a pruned branch of the surviving graph, or to a row. Membership agrees at its two ends. We first explain which pairs still admit the parenthesis description.

*Pairs outside the rows.*
The dual tree keeps its face-color proof. For a branch edge we need a vertex coloring that changes across that edge and no other surviving edge. One way to obtain it is to give that edge weight one in $\mathbb{F}_2$ and all others weight zero. Every final row has weight sum zero. Put the constant potential zero on the reduced vertices and undo the reduction. On reinserting a leaf set its potential to the neighbor's value plus the edge weight. On undoing a suppression, the two endpoint values differ by the sum of the weights on the subdivided path. Either end thus gives the same potential at the restored vertex. This works also when the ends coincide. The potential separates the chosen pair in the tour and is constant across all other branch pairs. Hence the branch pairs are noncrossing among themselves.

We first read the row positions and their partners. To recognize dual closings, keep the full tour numbering and treat the row positions as fixed points of $\sigma$. The closing test in Lemma 7.1 uses only triangular faces and the absence of crossings among dual pairs. Once those pairs are known, we read the branch parentheses in their own order.

*Order and partners of the rows.*
The original numbering on the layer output already gives a coherent orientation. Indeed, the strip triangles are coherently oriented and opposite banks induce opposite directions on identified segments. By (7.1), one bit suffices to choose between the supplied turn and its inverse on all faces at once. In the output table write $f'$ and $\alpha'$ for turn and mate. Starting at the boundary side of the first small triangle in an occurrence, the operation
$$
 S=f'\alpha'f'\alpha'f'
$$
advances one segment of the upper contour. This follows by passing through the two triangles between consecutive outer segments in Section 2.3. Thus $S^3$ advances one row. The middle segment is the second segment in either direction. For two starts $i,j$ we can read that the rows are opposite by testing
$$
 \alpha'S(i)=S(j).
$$
One starting position in the output thus determines the cyclic pattern of opposite rows. The test uses only turns and mates. We never ask which way the starting edge points.

For the input, erase the dual-tree crossings and the pruned excursions from the tour. The remaining positions occur in the physical boundary order up to the choice of a start and a direction. Here is the point where the corner tests enter. A dual-tree crossing preserves the lifted endpoint. Each deleted branch excursion returns to its attachment corner in the opened disk. To check this last assertion on corner classes, take any binary coloring respecting the identifications away from the rows. On each surviving edge outside the rows use the difference of its endpoint colors as weight, and give the row edges weight zero. The weights agree on opposite occurrences. The preceding potential construction applies. Its potential is constant on the connected union of the rows. Add the potential, shifted by that constant, to the coloring at the projected vertices. This makes the coloring constant through every gap and leaves both endpoint colors of every row segment unchanged. As binary colorings separate distinct corner classes, the end of a retained segment and the start of the next one agree in the open disk. The row and turn tests give the same incidence for the prescribed order. On a simple boundary cycle an oriented first edge determines all successors, proving the assertion.

Mark the $w$ retained positions, choose the first position and traversal sense, and mark the last segment of each row. Counting the ends gives the row indices, so the output pattern identifies the paired row. The two banks traverse this strip in opposite directions. Indeed the oriented facial walks oppose each other across every edge of the strip, and removing a pruned excursion does not change their order. Reversing the whole tour reverses both walks. Thus segment $i$ of a row of length $q$, numbered from zero, always pairs with segment $q-1-i$ of the other bank. The end marks suffice.

*A single word for the tour and the row marks.*
The output has $9d$ triangles, so the reader will know the number $d$ of directed rows at reconstruction time. We use six letters. As before, $D,X$ open and close dual pairs. Now $O,C$ refer only to branch pairs. Use $R$ for an ordinary row segment and $E$ for the last segment of a directed row. Thus the word locates the rows and their ends. Given the two starts, the direction and the output bit, we know the row partners by the preceding argument. The other two matchings follow by closing the most recent unmatched opening of the corresponding kind.

The distinction between branches and rows matters. We can forbid consecutive $OC$ for branch pairs by the same argument as in Lemma 7.1. We impose no such restriction across a row mark. Since both row letters are fixed positions of $\sigma$, the dual closing test still applies. In particular $DX$ and $DOX$ remain impossible.

Use the same states $A,B,F$ as in the terminal count, starting in $A$ at the empty prefix. Let the weights of $X,D,O,C,R,E$ be $z,a,b,b,r,e$, respectively. Here $b$ denotes a weight, not the homological rank. The potentials are $z,u_B,u_F$. When $X$ is forced, the only transition is from $A$ to $A$. Otherwise the weighted sums in states $A,B,F$ satisfy
$$
\begin{aligned}
 au_B+(2b+r+e)z&\le z^2,\\
 au_B+bu_F+(b+r+e)z&\le zu_B,\\
 au_B+(b+r+e)z&\le zu_F.
\end{aligned}
$$
Both row letters return to $A$. Each row of the following array satisfies these inequalities with $2^qr=2^{q+k}e=b$.
$$
\begin{array}{rrrrrrr|rrr}
 z&a&b&r&e&u_B&u_F&q&k&j\\\hline
 1916&958&512&1&1&1780&1404&9&0&744\\
 64&32&16&1&1&60&48&4&0&768\\
 1704&852&280&280&35&1658&1424&0&3&923
\end{array}
$$
Every complete word ends in $A$. Among the $M+2$ positions outside the dual pairs, $w-d$ carry $R$ and $d$ carry $E$. Applying the prefix sum argument from the empty prefix to all $W$ distinct words gives
$$
 W(za)^{M-1} b^{M+2}2^{-qw-kd}\le z^{3M},
 \qquad W\le\frac{za}{b^2}\left(\frac{z^2}{ab}\right)^M2^{qw+kd}.
$$
Direct integer multiplication gives $za\le32b^2$ and $(z^2)^{256}\le 2^j(ab)^{256}$ in all three rows. Thus $\lfloor jM/256\rfloor +qw+kd+6$ bits suffice. To parse the record before reconstructing the output, replace $d$ by $\lfloor (M-109)/18\rfloor $, using the area inequality proved in Section 8. All three estimates apply to the same set of words, so their minimum requires no extra choice bit.

The two starts and the direction give at most $18M^2$ choices. For $i=\lfloor M/256\rfloor $, the bound $18(256i+255)^2\le2^{i+22}$ follows by checking $i=0,1,2$ and then bounding the growth factor by two. Adding one bit for the output orientation gives $E_1(M,w)$.

□

## 8 One word controls two costs
Partition the history into runs of consecutive cuts. End each run with the next product layer or with the terminal cone. Runs of length zero are allowed. In each block $M$ now means the area *after* its $k$ cuts. A terminal block uses $w=0$ for accounting.

**Lemma 8.1 · Joint record**

With $D$ as in Theorem 1.3, the input type is determined by a word of at most $D+16g+26$ bits and a permutation of $g$ positions.

**Proof**

Let $u(q)$ be $q$ ones followed by a zero. Let $v(q)$ consist of $u(\lfloor q/256\rfloor )$ and the eight bits of the remainder. The terminal header is $u(0)v(M/2)u(k)$, since $M$ is even. A layer header is $u(1)v(w)v(M)u(k)$. Its length is $c+k$ where $c=21+\lfloor M/256\rfloor +\lfloor w/256\rfloor $.

After the header write $v(r)$ and the bits of Lemma 7.2. The cap field has length
$$
 b_*=9+\lfloor r/256\rfloor +B_* .
$$
Finish the block with the terminal or layer record. These fields can be parsed in forward order, even though we reconstruct the surfaces in reverse order.

| Block | Header | Caps | Last operation |
| --- | --- | --- | --- |
| Terminal | $\lfloor M/512\rfloor +k+11$ | $b_*$ | $E_0(M)$ |
| Layer | $c+k$ | $b_*$ | $E_1(M,w)$ |

**Table 3.** Bits in each block. The permutation is shared across the blocks.

The headers give the successive numbers $k$ of cuts. These sum to $g$ because the rank drops from $2g$ to zero in steps of two. Assign each block the next $k$ positions of $\{1,\ldots,g\}$. Translate its permutation to this interval. Their union is a single permutation. Knowing the word, the reader recovers the intervals and hence each local permutation by restriction and translation back. Even a block with zero cuts causes no ambiguity.

Read the terminal table first and undo its cuts. Then undo the preceding layer and its cuts, continuing back to the input. Each step restores a record with named positions. The fixed enumerations work for any numbering of the supplied table. Thus each word and permutation determine at most one type, even if several descriptions give that type.

Write $x=M-9d$ for the area lost in a layer and $P=M+14d+w$ for its volume in (2.3). At the terminal block use $x=P=M$.

*Restrictions from the surface.* Every cut reduces the rank by two, so a layer has even rank $a\ge2$. If the reduced spine has $u$ vertices, then $d+2=2(u+a)$ and $3u\le d$. In particular $2a\le d\le6a-6$. The rule $M>108a$ gives
$$
 d\ge4,\qquad M\ge18d+109 .
$$
Thus $d=12$ requires at least 325 faces, ruling out both $(M,d,w)=(218,12,12)$ and $(218,12,174)$. A terminal area of 16 is impossible as well. We start with at least 30 faces, cuts increase area, and layers leave $9d\ge36$ faces. These small examples illustrate why the test $18d<M$ alone loses information.

*Charging the blocks.* Set aside $16k+257r/256$ bits in each block. The unary cut count contributes $k$, the index contributes $15k+r$ apart from its area term and constant, and the length field costs at most $9+r/256$. In the terminal block the remainder is at most
$$
 11+\lfloor M/512\rfloor +10+\lfloor 9M/512\rfloor +E_0(M)\le26+3737M/1280 .
$$
For a layer the remaining cost $C$ is at most $E_1(M,w)+c+10+\lfloor 9M/512\rfloor $. Lemma 7.3 gives
$$
\begin{aligned}
 512C&\le1501M+4610w+30720,\\
 512C&\le1549M+2050w+30720,\\
 1536C&\le5833M+6w+64256.
\end{aligned}
$$
The last line uses $3\lfloor (M-109)/18\rfloor \le(M-109)/6$. Since $w\le M+2$, it gives $1536C\le5839M+64268\le6\cdot1947x$, where $2x\ge M+109$. The first two lines give $256C\le751x+2305(P-x)$ and $256C\le775x+1032(P-x)$, respectively. Indeed $P-x=23d+w$, and for either coefficient pair $(a,s)$, $(23s-9a)d\ge15360$ since $d\ge4$.

Each layer contributes $P-x=23d+w>0$. Thus when $V=0$ the terminal estimate applies to all of $X$. For $V>0$, the terminal coefficient $3737/5$ is below all three area coefficients. Sum with a fixed pair over all blocks before taking minima. The losses plus the terminal area sum to $X$, and the volumes sum to $p$. We charge each new face to its block of birth, so $\sum r=2L$ even when later caps cross earlier ones. Since $\sum k=g$, the length of the word is at most
$$
 26+16g+(B(X,V)+514L)/256 .
$$
Rounding down once gives $D+16g+26$.

□

**Proposition 8.2 · Exceptional fraction**

Write $h=\lfloor \log_2 g\rfloor $ for $g>0$, put $h=0$ at $g=0$, and set
$A(g)=18g+\lceil 3g/2\rceil +3h+37$.
For each integer $t\ge0$ there is a proper exceptional set of fraction at most $2^{-t}$ in $\mathcal{X}_g$. Every routed history on every presentation of every remaining type satisfies
$$
H<D+A(g)+\max\{1,t\}.\tag{8.1}
$$
**Proof**

For $g>0$ call a type cheap at level $k$ if some presentation admits a history with $D\le k$. There are fewer than $2^{k+16g+27}$ available words and at most $g!$ permutations. Keep both factorials in the count of generating pairs in the proof of Lemma 6.1. One cancels the cost of the permutation. The cheap fraction is at most
$$
 \frac{g!\,2^{k+16g+27}(4g+2)^3 2^{2g+1}}{(g!)^2}
 \le 2^{k+A(g)-H},
$$
since $4g+2\le2^{h+3}$ and $2^H\le g^g\le\exp(g)g!\le2^{\lceil 3g/2\rceil }g!$.
Set $s=\max\{1,t\}$. When $H\ge A(g)+s$, take the cheap types at level $k=H-A(g)-s$. Their fraction is at most $2^{-s}\le1/2$. Outside this set $D>k$, as required. In all other cases, including $g=0$, use the empty set.

□

**Upper bounds and first row of Theorem 1.3**

The cuts at ranks $2i$ used for Theorem 1.2 give $L\le\mathcal D(g)$. At genus zero the terminal cone costs 30. Suppose $g\ge1$. With no layer, $p=X$, and $\mathcal D(g)\ge108g$ gives the claimed bound. Otherwise compare each volume with the area it removes. Since $w\le M+2$, every layer saves
$$
 50x-9P=41M-576d-9w\ge32(M-18d)-18\ge3470.
$$
The last layer leaves at least 36 faces and positive rank. At least one further cut adds six or more faces. Thus the terminal cone contributes at least $41\cdot42$ to the same difference. Summing, we obtain
$$
 9p+5192\le50X\le100\mathcal D(g)+3600g+1500.
$$
Subtract 1500 from both sides. For the lower bound use $t=\lfloor H/2\rfloor $ in Proposition 8.2. Since $\max\{1,t\}\le H/2+1$ and $2\lceil 3g/2\rceil \le3g+1$, subtracting $H/2$ and doubling gives $H<2D+39g+6h+77$, including at $g=0$.

□

**Corollary 8.3**

For each $g$, at least half the types have the following property. Every routed history of every presentation satisfies
$$
256H<1032p,\qquad 256H<1947m+4408L+4992g+768h+9856 .
$$
If $C$ is a positive integer and $g\ge2^{\lceil (9(1947+4408C)+640)/32\rceil }$, then for at least half the types, every routed history of every presentation has $L>Cm$ and $p>Cm$. For $C=0$ it suffices that $g\ge1$.

**Proof**

Take $t=1$ in (8.1). At least half the types remain and $H<D+39g/2+3h+77/2$. From the definition of $D$,
$$
 256D\le1947m+4408L,\qquad 256D+257m\le\min\{1032p,1008p+1297V\}.\tag{8.2}
$$
Indeed, $514L=257(X-m)$ and $775+257=1032$. The first estimate gives the asserted length inequality. When $g=0$, the volume inequality follows from $H=0$ and $p\ge30$. For $g\ge1$ the credit $257m$ exceeds $256(39g/2+3h+77/2)$, since $h\le g$ and $m=72g+30$.

For $C>0$ the stated threshold gives $3100(C+1)+6h+77\le10h\le2^h\le g$. If $L\le Cm$, the second inequality in the statement would give
$$
 H<\frac{9}{32}(1947+4408C)g+\frac{39}{2}g+\frac{g}{2}\le H .
$$
Thus $L>Cm$ and $p\ge m+2L>Cm$.

□

**The first cuts.**

A history on an orientable input makes exactly $g$ cuts. Charging three edges to each cut gives $L\ge3g$. What forces a surplus even on the smallest positive genus? Before the first product layer, the cuts leave independent homology classes in the original surface. We will bound how many such classes can be carried by the vertices that the longer cuts reach.

**Lemma 8.4 · Support before the first product layer**

Start from a presentation in $\mathcal{X}_g$. For any initial run of $t$ cuts of total length $\ell$, put $a=\ell-3t$. There are $t$ independent classes of $H_1(Y;\mathbb{F}_2)$ with representatives supported on a common set of at most $4a$ vertices. In particular, $t\le3a$.

**Proof**

*Lifting all the classes together.* Give each triangle corner a bit. Call the sum of the two bits along a side its slope. Require the two slopes on each edge to agree. Then the sum of the bits across that edge at one endpoint equals the sum at the other. Use this common jump as the edge coefficient. The jumps sum to zero around each vertex, so they form a cycle. Conversely, integrate a cycle around each vertex link, starting with any bit. Even parity makes the assignment consistent, and equal jumps give equal slopes.

The cycle bounds precisely when the slopes are differences of a vertex potential. Indeed, adding that potential to all corners preserves the jumps and makes each face constant. The jumps then give the boundary of the faces marked one. Conversely, subtract a face labeling with the specified boundary. Zero jumps make the remaining bits constant around each vertex.

Work backward through one cut. In each of its two caps, add to every rim vertex the slope of its spoke, at all corners of that vertex. This linear operation preserves jumps. Every spoke now has slope zero, and so does each rim edge by the triangle equation. Discard the caps and identify the banks. The slopes agree across the seam. If the restricted slopes admit a potential on the split surface, that potential is constant on each rim separately. Giving each center the value on its rim extends the potential across both caps. Undoing the adjustment recovers a potential for the original slopes.

Adjoin the cut cycle itself. It cannot bound, since a face labeling would be constant across all uncut edges and hence constant by dual connectivity. Its slopes do admit a potential after splitting, since its jumps vanish inside each split link. Thus in any relation modulo boundaries, splitting removes the cut term and the preceding extension gives a relation among the later classes. Induction forces their coefficients to vanish, then the cut coefficient vanishes as well.

*Where the jumps can occur.* Initially every three-cycle bounds a face. Indeed, the old graph is bipartite. A private vertex has just two old neighbors and forms a face with them. Each of the three walks in Section 6 visits each node once and each midpoint at most once, by the cyclic permutation of departures and the two distinct matching colors. Thus two adjacent private vertices sharing an old neighbor flank the same visit and form a band face with it. A triangle of private vertices lies in a triangulated polygon without interior vertices and is a face.

This property at an original vertex persists until a cut visits it. No new center is adjacent to an untouched vertex. A triangle there projects to an old triangle (splitting never joins two copies of one vertex or copies of nonadjacent old vertices), and the face at that vertex retains precisely the incident copies of the other two vertices. Hence a first visit cannot be by a three-edge cut, which would isolate a dual face. An untouched vertex has zero jumps in every lifted class, by backward induction. A cut of length $k\ge4$ reaches at most $k\le4(k-3)$ new original vertices. Their union $U$ therefore has size at most $4a$.

*Dimension on the support.* If $U$ is the entire vertex set, then $4a\ge17(2g+1)$ and $t\le g$ suffices. Otherwise consider a component of the induced graph on $U$, with vertex set $B$, $z$ vertices, $e$ edges and $f$ internal faces. Its image in homology has dimension at most
$$
 e-z+1-f .
$$
Indeed, the cycle space has dimension $e-z+1$. The internal face boundaries are independent because a nonempty collection of faces with zero boundary would contain all faces by dual connectivity.

Write $z=u+v$, with $u$ nodes and $v$ other vertices. Let $o$ count triangles meeting the component in one or three vertices. Counting each triangle by how many of its corners are selected gives
$$
 4(e-f)+o=\sum_{x\in B}d_Y(x)\le9u+6v.
$$
In the link of each selected node mark the selected neighbors. If there are $s_x$ marks, at least $9-2s_x$ consecutive pairs have equal status, and at least one does by odd parity. Each such pair contributes to $o$, and no face contains two nodes. Thus $o\ge u$ and $o\ge9u-2s$, where $s=\sum_x s_x$. If $b'$ of the other vertices are midpoints, the incidences with them number at most $\min(3u,2b')$. Each private vertex touches at most one node. Hence
$$
 2s\le 3u+2b'+2(v-b')=3u+2v,\qquad
 4(e-f)\le\min\{8u+6v,3u+8v\}.
$$
Weight the two bounds by $5/7$ and $2/7$ to get $14(e-f)\le23z$. It follows that $e-z+1-f\le 9z/14+1$. This is at most $3z/4$ for $z\ge10$. For $z=6,7,8,9$ the integer bounds are $4,5,6,6$. For $z\le4$ use $e\le\binom z2$.

For $z=5$ we need $e-f\le7$. If every degree in the component is at most three, then $2e\le15$. Otherwise one vertex sees all four others. Every edge between those four completes a distinct facial triangle with that vertex, so $f\ge e-4$. Summing the dimension bounds gives $t\le3|U|/4\le3a$.

□

**The bound without exceptions in Theorem 1.3**

Stop just before the first product layer, or at rank zero if there is none. With the notation of Lemma 8.4, the rank is $2(g-t)$ and the area is $72g+30+6t+2a$. By the rule for a layer, or trivially at rank zero,
$$
 216(g-t)<72g+30+6t+2a,\qquad
 144g<222t+2a+30\le668a+30.
$$
Each remaining cut costs at least three, so $a\le L-3g$. Divide by four and round down to obtain $36g\le167(L-3g)+7$. For $g\ge1$ the excess is at least one. It is at least $g/5$ for $g\ge3$ by the same inequality, and for the two smaller genera by integrality.
The first change of mesh also has a volume cost. Put $A=L-3g$. At rank $b$ the reduced spine has at least one vertex, hence $d\ge2b$ darts. Each weight is positive. A layer adds $P$ tetrahedra to the record but removes only $M-9d$ triangles. Its contribution to $p-X$ is therefore
$$
 P-(M-9d)=23d+w\ge24d\ge48b.
$$
All later contributions are nonnegative. At the first layer $b=2(g-t)$, and without a layer $t=g$. In both cases $t\le3a\le3A$ gives
$$
 p\ge78g+30+2A+96\max\{0,g-3A\}.
$$
In particular $p+286L\ge1032g+30$. When $A\ge\lceil g/3\rceil $ the first three terms suffice. Otherwise $g-3A\ge1$, and the surcharge covers the missing $2\lceil (g-3A)/3\rceil $ units.

□

**An effective starting genus.**

Write $u(n)=\lfloor \log_2(n+1)\rfloor $, $T=g\log_2(g+1)$ and $S=H+g$. Then $gu(g)\le T\le S$. We claim
$$
 \mathcal{B}(n)\le140nu(n),\qquad \mathcal D(n)\le187nu(n).
$$
Both sums have nondecreasing increments, so their averages are largest at the right endpoint $n=2^{u+1}-2$ of each interval with $u(n)=u$. For $u=1,\ldots,6$, the values of $\mathcal{B}$ at these endpoints are $163,1125,5454,16794,43146,102870$. For $u=1,\ldots,4$, those of $\mathcal D$ are $322,2238,7854,20922$. For larger $u$, summing the ceilings as in the proof of Theorem 1.2 bounds the averages by $108(u+2)\le140u$ and $108(u+3)\le187u$, respectively. The empty sums vanish.

For $g\ge1$ a single history therefore satisfies
$$
 L\le187gu(g)\le187T,\qquad p\le2238gu(g)\le2238T .
$$
For $g\ge7$, substitute $u(g)\ge3$ in $9p\le18\,700gu(g)+3600g-3692$. For $1\le g\le6$ substitute the six values of $\mathcal D(g)$ directly in Theorem 1.3. At $g=6$ this gives $p\le26\,856$ by integrality.

Outside the respective exceptional sets of Theorem 1.3, all histories satisfy
$$
 \begin{array}{lll}
 \text{first row} & T\le S<388L, & 32(S+104g)<258p,\\
 \text{joint row} & T\le S<195L, & 32(S+50g)<129p.
 \end{array}
$$
For $h<17$, use $S\le17g$, $L\ge3g$, and $p\ge78g$. For $h\ge17$, take $(t,b)=(2,39)$ for the first row and $(1,41/2)$ for the joint row. Both satisfy $H<tD+bg+6h+77$. By (8.2), $256S<1032tp-257tm+256((b+1)g+6h+77)$. Using $6h+2144\le g/40$ leaves a deduction of at least $256\cdot104g$ in the first row and $256\cdot50g$ in the second.

For length use the last line of $B$. From $256D\le1947m+4408L$ and $6h+2144\le g/40$ we get
$$
 h<t(1947\cdot72+4408L/g)/256+b+1/40.
$$
Take $j=1245$ in the first row and $j=624$ in the joint row. For $h<j$, the unconditional bound $36g\le167(L-3g)+7$ gives $S/L\le167j/(537-7/2^{17})$. For $h\ge j$, solve for $L/g$ to obtain
$$
 \frac SL<\frac{4408t(h+1)}{256(h-b-1/40)-1947\cdot72t}.
$$
The denominator is positive from $j$ onward and the ratio decreases. At $h=j$ both estimates are below 388 and 195, respectively.

The combined estimates hold from genus one. Counting alone takes much longer to beat the geometric bounds. The table gives sufficient exponents $h_0$ for each strict inequality to hold from $g=2^{h_0}$ onward. Write
$$
 p_0=78g+30+2\lceil g/3\rceil ,\qquad L_0=3g+\lceil (36g-7)/167\rceil .
$$
$$
\begin{array}{l|rrrr}
 &p>78g+30&L>3g&p>p_0&L>L_0\\\hline
 \text{First row}&507&1238&512&1245\\
 \text{Joint row}&255&620&257&624
\end{array}
$$
For length substitute $L\le3g$ or $L\le537g/167+1$ into $256D\le1947m+4408L$. For volume we can use the sharper bound at $V=0$. Indeed, $p\le78g+30$ and $L\ge3g$ force $V=0$. More importantly, if $p\le p_0$, the compensation inequality $1032g+30\le p+286L$ implies
$$
 286(L-3g)\ge96g-2\lceil g/3\rceil >286(\lceil g/3\rceil -1).
$$
Thus $L\ge3g+\lceil g/3\rceil $. Since $p\ge m+2L$, equality holds throughout the volume bound and $V=0$. Substitute the respective upper bounds on $p$ in $1280D\le5022p-1285m$, using $p_0\le236g/3+32$. The additive terms, including rounding, contribute at most $6h+2144\le g/40$ in each comparison. These exponents are sufficient and need not be minimal.

## 9 A width obstruction on the boundary
A long history need not give a large final chain. We can still ask whether a filling can have a simple pattern of incidences. For a tetrahedral chain $Q$ let $I(Q)$ be the bipartite graph on its vertices and its tetrahedra, with an edge for each incidence. In this section a filling can use any number of tetrahedra and any vertex loads.

In their work on sparse representations of 3-manifolds, Huszár and Maria [9] study the dual graph of a triangulation. Our graph $G_Y$ lives entirely on the prescribed surface. Passing from $G_Y$ to $I(Q)$ uses only the incidence of each boundary triangle with a tetrahedron. This is why the transfer applies to a binary chain even when its support has singularities. Bounded-degree expanders already illustrate how a linear number of vertices can force linear width via balanced separators. Baste, Noy, and Sau [11] count labeled graphs of bounded treewidth. Here we need a fraction among unmarked surface types and a transfer to every filling of the prescribed boundary.

**Lemma 9.1 · Counting records**

Suppose a dictionary of at most $2^s$ records assigns at most one member of $\mathcal{X}_g$ to each record. If
$$
 s+t+30g+12\le 2H ,
$$
the fraction of types that have a record is at most $2^{-t}$.

**Proof**

There are at most $2^s$ types with a record. The hypothesis excludes $g=0$. For $g>0$, $4g+2\le 2^{h+4}$ and $h\le g$, so $(4g+2)^3 2^{5g+1}\le 2^{30g+12}$. Lemma 6.1 gives $2^{2H}\le g^{2g}\le|\mathcal{X}_g|\,2^{30g+12}$.

□

For example, the unlabeled isomorphism type of a filling determines its boundary type by parity. If a class has at most $2^{cN}$ filling types of volume at most $N$, the lemma applies with $s=\lceil cN\rceil $. We next use records of the boundary graph itself, so no estimate on the number of fillings is needed. In the next proof we return to (6.1) directly. This allows the factor $g^{2g}$ to cancel against the cost of the slots before we round the record length.

**Proposition 9.2 · Boundary width and transfer**

For $g\ge0$, outside a fraction at most $2^{-(g+1)}$ of $\mathcal{X}_g$, every presentation and every binary filling $Q$ satisfy
$$
 g<1700(\operatorname{tw} G_Y+1),\qquad
 g<3400(k+1),\quad g\le6799k,\qquad k=\operatorname{tw} I(Q).
$$
**Proof**

A simplicial isomorphism preserves the boundary graph. Relabeling a chain also preserves its incidence graph. We may therefore count using any presentation and apply the transfer after any injection of the boundary labels.
*What the count needs.*
Give every vertex of $G_Y$ a home in a rooted binary tree. At each node $a$ keep a list of at most $K$ vertices, including those with home $a$. If the subtree at $a$ contains the home of just one endpoint of an edge, the list at $a$ must contain at least one endpoint. Call this a layout of capacity $K$. We will exclude layouts with $1700K\le g$ on all but the stated fraction of types.

Root a tree decomposition and replace any node with many children by a chain of copies of its bag, attaching one child at a time. Choose a home for each vertex among the bags containing it. In a decomposition of $G_Y$, the bags themselves give lists of capacity $\operatorname{tw} G_Y+1$ when the width is minimum. Indeed the subtrees of adjacent vertices intersect.

*Two vertices per tetrahedron.*
Start instead with a decomposition of $I(Q)$ of width $k$. At $a$ keep each boundary vertex in the bag. For each tetrahedron in the bag, take only its boundary vertices and split them according to whether their homes lie in the subtree at $a$. Add the smaller part, breaking ties arbitrarily. Each tetrahedron contributes at most two vertices, so the list has size at most $2(k+1)$.

Consider a boundary edge with separated homes. It belongs to a boundary triangle and hence to a tetrahedron. If that tetrahedron occurs at $a$, its smaller part contains one endpoint. Otherwise the subtrees of both endpoints meet the subtree of the tetrahedron. Their union with it connects the two homes through $a$, so a bag entry at $a$ is an endpoint. This proves the layout property. We need no connectedness condition on the new lists. The desired inequalities now follow from $g<1700K$, since $k\ge1$ gives $g\le3400(k+1)-1\le6799k$.

*Counting boundaries.*
Suppose a layout has $1700K\le g$. Since some vertex has a home, $K\ge1$ and $g\ge1700$. For each of the $2g+1$ labels in $X$, take its two nodes and the three midpoints on the edges leaving its first node. These sets are pairwise disjoint and connected, since matching zero joins the two nodes through a midpoint. Give the label the home of its first node. Let $C_a$ consist of the labels represented in the list at $a$. Thus $|C_a|\le K$ and $C_a$ contains all labels with home $a$.

For $y=v(x)$ or $y=u(x)$, a boundary edge joins the two sets. If the cut separates the homes of the labels, a path in their union between the first nodes has an edge whose endpoint homes are separated. Thus $x$ or $y$ lies in $C_a$.

*Choosing classes.*
Set
$$
B=136,\quad t=\lfloor g/68\rfloor +1,\quad q=\lfloor g/32\rfloor ,\quad d=\lfloor 272g/1700\rfloor .
$$
We need three inequalities,
$$
 2g+1\le Bt,\qquad 2t+K\le q,\qquad 2BK\le d .
$$
For the first, $Bt>2g$. For the second, $2t+K\le g/34+2+g/1700\le g/32$ for $g\ge1700$, and the left side is integral. The third follows from $2B=272$.

While at least $t$ labels remain, choose a deepest subtree with at least $t$ remaining labels whose homes lie in it. Each child subtree has fewer than $t$, and at most $K$ homes lie at the root. Remove these labels as one class and mark the labels of $C_a$ at its root $a$. A final smaller class needs no cut. If it is nonempty, the cuts remove fewer than $2g+1\le Bt$ labels, so there are at most $B-1$ cuts. We obtain at most $B$ classes, each of size at most $q$, with at most $BK$ marked labels in all. Denote their union of marks by $S$. At the first cut separating $x$ from $v(x)$ or $u(x)$, at least one of the two labels is marked.

*Encoding the permutations.*
Give the classes distinct colors in $[B]$. For each $r\in\{v,u\}$, record the mask of $S\cup r^{-1}S$ on $X$, together with the colors of $r(x)$ at the selected positions, padded to $d$ entries in a fixed order. This is possible since $2|S|\le d$. At every other position the color stays the same. Record the color of $\ast$ and, for each $x$, the slot of $u(x)$ within its destination class, using a fixed ordering of the alphabet.

Starting at $\ast$ and following the known cycle $v$, we recover all colors from the first mask and its destinations. The second mask then gives the color of every $u(x)$. Its slot determines the actual label. By Lemma 6.1 this recovers the generating pair and thus the unmarked type. No choice of a tree or a presentation is needed by the reader.

*Counting the records.*
The masks are sparse. Put $N=2g+1$ and $z=\lceil N/11\rceil $. Giving each unmarked position weight 16 yields
$$
 16^{N-d}\sum_{i=0}^d\binom Ni\le17^N\le16^N2^z,
$$
since $17^{11}\le2\cdot16^{11}$. Thus each mask costs at most $4d+z$ bits. With $B\le2^8$, $B^8\le2^{57}$ and $B^{2d}\le2^{\lceil 57d/4\rceil }$, the initial color, masks, destinations and slots give at most
$$
 B\,2^{8d+2z} B^{2d}q^{2g+1}
 \le2^{8+8d+\lceil 57d/4\rceil +2z}q^{2g+1}
$$
records. Multiply by $2^{g+1}(4g+2)^3 2^{5g+1}$ and apply (6.1). Since $2^{10g}q^{2g}\le g^{2g}$ and $q\le g$, it suffices to check
$$
 (4g+2)^3g\,2^{10+8d+\lceil 57d/4\rceil +2z}\le2^{4g}.
$$
Using $4g+2\le2^{h+4}$ and $g<2^{h+1}$, the exponent on the left is at most
$$
 4h+26+\left(\frac{89\cdot272}{4\cdot1700}+\frac4{11}\right)g\le4g.
$$
Indeed $4h+24\le g/18$ follows at $h=10$ from $g\ge1700$ and for $h\ge11$ by induction using $g\ge2^h$. The two remaining units fit since $1/18+89/25+4/11+2/1700<4$. This proves the stated exception bound.

□

**Second row and boundary assertion of Theorem 1.3**

Use $t=g+1$ in Proposition 8.2. Together with the exceptions of Proposition 9.2 we discard at most a fraction $2\cdot2^{-(g+1)}=2^{-g}$. On the remaining types the width bound holds for every filling, and every routed history satisfies
$$
H<D+20g+\lceil g/2\rceil +3h+38 .
$$
□

## 10 What the lower bound leaves open
The same cut can have a small local description and a long boundary. The obstruction comes from the amount of information that all the cuts and product layers together must preserve. Recovering cap pairs without a chronological list leaves only $g$ partner addresses. Recovering a layer from its physical turns avoids an independent permutation of its rows. Both savings enter the comparison with the two permutations in Lemma 6.1.

**Uniform constants for the upper bounds.**

Use $\mathcal{B}(b)\le140bu(b)$ and $b\bmod2\le b$. For $e\ge1$, the estimate $\mathcal{B}(e)\le108e(\log_2 e+2)$ and $6e\le E$ (hence $4e<E+1$) give $\mathcal{B}(e)\le18E\log_2(E+1)$. Thus
$$
 \begin{aligned}
 U(m,b)&\le164\,794m+47\,663\,796b\log_2(b+1),\\
 |Q|&\le16\,084\,768m+5\,875\,200E\log_2(E+1).
 \end{aligned}
$$
The second line uses (5.2). For the direct handlebody, $\mathcal D(g)\le187gu(g)$ gives the bound $3312m+1\,196\,800g\log_2(g+1)$. All three estimates hold from the first admissible size, since $\mathcal{B}(0)=J(0)=0$.

**Problem 10.1**

For each $K$, do constants $C_K,D_K$ exist such that every closed connected simplicial surface with $m$ triangles and maximum degree at most $K$ bounds a chain over $\mathbb{F}_2$ with at most $C_Km$ tetrahedra and load at most $D_K$?

Theorem 1.1 gives this conclusion when $b\log(2+b)\le c m$, with the volume constant depending also on $c$. Theorem 1.3 rules out a uniform linear recorded volume for the specified histories. A different construction, or a way of canceling tetrahedra after recording many of them, could still yield a linear chain. For comparison, the question of a genus-independent linear bound for manifold fillings in [1] concerns a different output. Theorem 1.2 gives linear handlebody volume whenever $g\log(2+g)\le cm$, with constant depending on $c$.

**What happens with real weights?**

For an oriented real two-cycle $Z$ of mass $m>0$, take $N=\lceil m\rceil$ fresh vertices. Average the $N$ cones over $Z$, one from each vertex. Since $\partial(a*Z)=Z-a*\partial Z$, this chain has boundary $Z$ and mass $m$. With load measured by the sum of absolute coefficients, each old vertex keeps its original load and each new vertex has load $m/N\le1$. The support can have $N$ times as many tetrahedra as a single cone. Moreover, a binary cycle need not admit a coherent orientation on its support. The averaging calculation concerns weighted real chains only. It does not establish a relaxation gap for the binary problem.

## Formal verification
The Lean formalization gives the binary filling, the direct filling by a ball with $g$ handles, and the two minima in Theorem 1.3 on the same set of types. For the direct filling the certificate includes the marked boundary and the two-sheeted product described above. The companion spells out the geometric model and the passage from integer estimates to real logarithms. We compiled 1,145 base modules and nine further modules with Lean 4.35.0-rc3. The census of 18,077 distinct local names found only `propext`, `Classical.choice`, and `Quot.sound`.

## Acknowledgments
The author is deeply grateful to his wife María Paz and his children Lucas, Juan Cristóbal, Francisca, Raimundo, and Benjamín for their love, patience, and support.

## Use of artificial intelligence and computational tools
ChatGPT/Codex, by OpenAI, was used to explore the arguments, develop and check Lean proofs, and prepare and revise the manuscript. Certo Math 0.40.0, a tool for checking computer-assisted mathematical arguments, checked exact rational certificates for the terminal and product records, the dyadic bounds, and the degree excess. The certificates concern the specified relaxations. Lean checks the integer inequalities independently. Python was used to audit the verification records. The author remains responsible for the arguments, citations, code, and presentation. No AI system is listed as an author.

## References
**[1]** R. Kowalick, J.-F. Lafont, and B. Minemyer.
*Filling triangulated surfaces*.
Geometriae Dedicata **202** (2019), 373–386.
[doi:10.1007/s10711-018-00419-9](https://doi.org/10.1007/s10711-018-00419-9).
[Author manuscript](https://par.nsf.gov/servlets/purl/10121108).

**[2]** F. Manin and S. Weinberger.
*Quantitative PL bordism*.
Duke Math. J., to appear. [arXiv:2311.16389v3](https://arxiv.org/abs/2311.16389v3).

**[3]** F. Manin, B. Tshishiku, and S. Weinberger.
*Morse complexity of homology classes*.
[arXiv:2607.20259](https://arxiv.org/abs/2607.20259) (2026).

**[4]** J. C. Cha and G. Lim.
*Quantitative bordism over acyclic groups and Cheeger–Gromov $\rho$-invariants*.
[Geom. Topol. **30** (2026)](https://doi.org/10.2140/gt.2026.30.1899).
[arXiv:2404.11885v3](https://arxiv.org/abs/2404.11885v3).

**[5]** G. Lim.
*Quantitative asphericalization and Gromov's linear bordism problem*.
[arXiv:2609.25116](https://arxiv.org/abs/2609.25116) (2026).

**[6]** L. Guth, H. Parlier, and R. Young.
*Pants decompositions of random surfaces*.
Geom. Funct. Anal. **21** (2011), 1069–1090. [arXiv:1011.0612](https://arxiv.org/abs/1011.0612).

**[7]** É. Colin de Verdière, A. Hubard, and A. de Mesmay.
*Discrete systolic inequalities and decompositions of triangulated surfaces*.
Discrete Comput. Geom. **53** (2015), 587–620.
[doi:10.1007/s00454-015-9679-9](https://doi.org/10.1007/s00454-015-9679-9).

**[8]** P. Doyle, M. Ellison, and Z. Wang.
*Filling a triangulation of the 2-sphere*.
[arXiv:2303.10773v3](https://arxiv.org/abs/2303.10773v3) (2025).

**[9]** K. Huszár and C. Maria.
*On sparse representations of 3-manifolds*.
42nd International Symposium on Computational Geometry (SoCG 2026), LIPIcs.
[doi:10.4230/LIPIcs.SoCG.2026.58](https://doi.org/10.4230/LIPIcs.SoCG.2026.58).
[arXiv:2512.05779v2](https://arxiv.org/abs/2512.05779v2).

**[10]** P. Doyle, M. Ellison, and Z. Wang.
*Taut fillings of the 2-sphere*.
[arXiv:2505.09736](https://arxiv.org/abs/2505.09736) (2025).

**[11]** J. Baste, M. Noy, and I. Sau.
*On the number of labeled graphs of bounded treewidth*.
European J. Combin. **71** (2018), 12–21.
[doi:10.1016/j.ejc.2018.02.030](https://doi.org/10.1016/j.ejc.2018.02.030).
[arXiv:1604.07273](https://arxiv.org/abs/1604.07273) (2016).
