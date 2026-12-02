# Explicit geometric cover for the normalized canonical wedge chart

For a normalized positive unique-maximal-entry determinant chart, divide each axis into \(K\) equal bins. The cover below uses at most \(K\) disjoint inner rectangles and at most \(K+\min(K^2,100K+64)\) disjoint outer rectangles. The area gap is at most \(\min(4,400/K+256/K^2)\). The construction accounts for norm components with no grid-line intersection and retains all signed and strict endpoints.

The unchanged explicit completed-sum bound applies to each box. The separate totient progression and global tie costs remain to be priced.

## Region and exact physical cuts

For ordered eligible shifts \(s<t\) with even \(h=t-s=2H\), use the pinned even or odd determinant chart with its fixed positive determinant \(J_0\). In the even chart \(J_0=H/2\) when that chart exists, and in the odd chart \(J_0=H\). As in the pinned proof, rotate the unique maximal entry to a positive top-left pivot \(a=gA\). Write
\[
 x=b/a,\qquad y=c/a,\qquad z=J_0/a^2,\qquad d/a=xy+z .
\]
This follows from \(ad-bc=J_0\). The strict pivot inequalities are \(|x|<1,|y|<1,|xy+z|<1\).

The two canonical vectors give four closed linear inequalities in the matrix entries. For example the odd chart before rotation uses the rows of \(u_1,u_2-u_1,v_1,v_2-v_1\), up to positive factors,
\[
 (1,1,-1,1),\quad (0,-1,1,0),\quad(-1,-1,-1,1),\quad(0,1,1,0).
\]
These follow from \(u-v=(a+b,a-b)\), \(u+v=(d-c,d+c)\). For the even chart use \(u-v=2(a,b), u+v=2(d,-c)\), which likewise gives four linear inequalities. Every inherited signed permutation preserves the linear form of these restrictions. After division by \(a>0\), any such row has the form
\[
 p(x,y)=c_0+c_1x+c_2y+c_3xy\ge0,
\]
where \(c_0\) includes its contribution from \(z\). The two strict inequalities for \(|xy+z|<1\) are bilinear of the same form. Thus at most six bilinear inequalities accompany the square and the norm constraint.

For a fixed physical cutoff \(n\le C\), the norm condition is
\[
 F(x,y)=1+x^2+y^2+(xy+z)^2-\rho_C\le0.
\]
Here \(\rho_C=(C-s-H)/a^2\) in the even chart and \(2(C-s-H)/a^2\) in the odd chart. The earlier exact norm reductions also give real cut parameters of this form, and the cover works for arbitrary real \(\rho_C\). Each vertical fiber is an interval, possibly empty or a singleton, since the norm is a quadratic in \(y\) with leading coefficient \(1+x^2>0\), and the other constraints are linear in \(y\).

In the physical windows the cut pairs are \((L,U)=(0,\lfloor X\rfloor)\) and \((\lfloor X\rfloor,\lfloor2X\rfloor)\). Use the cover separately at \(C=U,L\) and subtract the counts with \(n\le C\). This keeps an atom at \(n=U\) and subtracts one at \(n=L\). It also preserves the exact signed count over the integer denominator \(W=U-L\) in the frozen \(8\bmod60\) score. Throughout, the fixed congruences are those of the pinned graph for the original labels and the physical represented residue. In particular the same graph, modulus, multiplier and class restrictions are passed to every rectangle, including singular lifts. Ordered labels are preserved, including each label of a shared numerical shift when paired with another shift. [Public witness definition](https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A303/A303656.seq)

## Marking boundary cells with an explicit bound

Let \(t_i=-1+2i/K\), \(0\le i\le K\). The geometric cells used for marking are the closed squares \([t_i,t_{i+1}]\times[t_j,t_{j+1}]\). The actual partition cells are half-open to avoid double counts. In each coordinate use \([t_0,t_1]\) for the first interval and \((t_i,t_{i+1}]\) for the others. Thus a point on a grid line belongs to exactly one cell. Mark the cells touching the four square edges, at most \(4K\). Ignore constant constraints that hold everywhere and return an empty cover if a constant constraint fails.

For a nonconstant bilinear polynomial \(p(x,y)=A(x)+B(x)y\), mark every closed cell containing a zero on a grid line. A nonidentically-zero vertical or horizontal restriction has at most one root. Thus the finite grid-line intersections account for at most \(2(K+1)\) points, each belonging to at most four closed cells. If \(B\) is nonzero as a polynomial, mark also all cells touching any vertical line with \(B(x)=0\). There is at most one such line. This already covers an identically-zero vertical restriction. At most one horizontal grid line can be identically zero for a nonzero bilinear polynomial, and its adjacent cells are included in the mark. Each exceptional line touches at most \(2K\) cells, so the total for one bilinear is at most
\[
 8(K+1)+4K=12K+8.
\]
If \(B\) is identically zero, the zero set is just the one possible vertical line \(A(x)=0\) and the same bound suffices.

All bilinear zero hits are covered. Otherwise an unmarked cell with an interior zero lies in a closed column avoiding the exceptional vertical line. Its zero graph \(y=-A(x)/B(x)\) is continuous there. Starting at the zero, it must hit a horizontal cell edge or reach a vertical edge within the cell. Both outcomes contradict the absence of marked grid crossings. The proof includes an internal vertical component and an entire horizontal line.

For the norm polynomial each grid restriction is quadratic, with strictly positive leading coefficient. There are at most \(4(K+1)\) grid-line intersection points. Also mark all columns touching any zero of the discriminant divided by four,
\[
 \Delta(x)=(1+x^2)(\rho_C-1-x^2)-z^2.
\]
Its leading coefficient is \(-1\) as a quartic, so it has at most four real roots. These columns cost at most \(8K\) cells. Away from them, if a zero exists inside a cell, its root graph
\[
 y=\frac{-zx\pm\sqrt{\Delta(x)}}{1+x^2}
\]
is continuous throughout the closed column. The same crossing argument applies. Thus norm marks are at most \(16(K+1)+8K=24K+16\), including isolated or internally contained norm boundary components.

Summing over the square, the six bilinears and the norm gives at most
\[
 B_K=\min(K^2,100K+64)
\]
marked cells. For verification at rational parameters, root incidence on an interval is decided by exact rational minima and maxima of a quadratic. This uses its endpoint values and the vertex if present. For discriminant incidence, map the interval to its squared range and use the quadratic \(\rho_C-1-z^2+(\rho_C-2)t-t^2\). Closed tests check roots exactly at signed grid endpoints and avoid algebraic rounding.

## Constructing disjoint boxes and pricing their lattice error

Every unmarked closed cell has constant signs for all nonconstant constraints. Test a rational center and accept the cell if it lies in the region. Any run of unmarked cells in a column can use one test, since its closed union is connected with no constraint zeros. In each column, if any cells are accepted, put the entire block from the lowest to highest accepted row in the inner cover. This fill lies in the region by the interval property of every vertical fiber, even when an intervening row is marked. This uses at most one inner rectangle per column. Form the outer cover by adding all marked partition cells outside the inner blocks, each as one rectangle. Every unmarked cell meeting the region was included in the inner cover. Both covers are disjoint under the exact partition convention, and the inclusions are pointwise. The number of extra outer cells is at most \(B_K\), so the area difference is at most
\[
 G_K=\frac{4B_K}{K^2}=\min(4,400/K+256/K^2).
\]
The box counts and area bound are independent of the pivot, determinant and cut.

The exact graph-coordinate bounds of any rectangle follow by its affine coordinate maps. Under a negative slope interchange the endpoints and their inclusion flags. This applies also to intervals entirely on the negative side. The residue pins and the unit progression steps remain fixed. For any such graph with density \(\kappa\) per unit normalized area, let the previously proved explicit completed-sum error per rectangle, including its real endpoint rounding, be \(E_{\rm rect}\). The disjoint covers give the following usable inequality for the exact chart-region count \(N_{\mathcal R}\):
\[
 \left|N_{\mathcal R}-\kappa\,|\mathcal R|\right|
 \le \kappa G_K+(K+B_K)E_{\rm rect}.
\]
Indeed sum the unchanged rectangle estimates for the inner and outer covers, and compare their areas to \(|\mathcal R|\). On the lower side there are at most \(K\) rectangle errors, and on the upper side at most \(K+B_K\). Endpoint or boundary atoms are included according to the actual partition and chart constraints. For the physical interval, subtract the two cutoff counts and add the two absolute errors. The cover can also be used on just one initial cut. This inequality does not price the globally excluded tied-maximal-entry matrices.

For a fixed choice of chart, sector and reduced class, the geometric area error can be summed explicitly over pivots. If \(Q\) is its graph modulus and \(G\) the number of complete first-coordinate residues, then \(G\le Q\). The per-unit normalized interval scales in the two graph coordinates are at most \(A,gA\) before progression step divisions, and \(Q\ge A\). Thus \(\kappa\le gA\). For \(gA\le T\), summing \(\kappa G_K\) over pivots of determinant \(J_0\) costs at most
\[
 G_K T^2\sum_{g\mid J_0}\frac1g ,
\]
using \(\sum_{A\le T/g} gA\le T^2/g\) whenever the sum is nonempty. This can be combined with the preceding explicit completed-sum pivot bound, with \(K+B_K\) as the now-priced rectangle factor.

For later Abel summation the geometry also gives explicit variation constants. For fixed \(x,y\), let \(r=a^2\). The pivot and wedge restrictions each cut an interval in \(r>0\), since their only dependence is affine in \(J_0/r\). The unnormalized norm is
\[
 (1+x^2)(1+y^2)r+2J_0xy+J_0^2/r,
\]
which is convex in \(r>0\). Therefore the full admissible set in \(a>0\), for one initial cut, is an interval. Its indicator has variation at most two. Integration over the containing square proves that the area \(f(a)=|\mathcal R_a|\) has variation at most \(8\). On \(0<a\le T\), \(a f(a)\) has variation at most \(12T\) by the product bound and \(f(a)\le4\). These geometric facts do not price the totient discrepancy paired with this variation.

## Exact controls and scope

The exact replay checks the two singular native \(8\bmod60\) examples from the completed-sum stage. The shifts \((4,14)\) at \(n=248\) have an even pivot \(A=20,Q=400\), while \((2,652)\) at \(n=2828\) have an odd pivot \(A=5,Q=25\); in both cases \(\gcd(k,Q)=5\). The graph is enumerated separately on the containing signed square. The exact cover counts use the unchanged completion code, and the rotated inequalities are checked against reconstruction of the two canonical vectors. Both initial and dyadic integer cuts are evaluated, including an occurrence at an exact upper or lower endpoint.

A native control exhibits the defect of marking the norm boundary by grid-line crossings alone. At \(s=2,t=652,n=3548\) in this same residue class, the vectors \((39,45),(36,40)\) give rotated entries \((80,-5,1,4)\), with \(A=16\). Here \(z=325/6400\) and \(\rho_C=6442/6400\), so \(0<\rho_C-1-z^2<(1-z)/9\). The entire norm sublevel lies inside the middle cell of the \(3\)-by-\(3\) grid, because
\[
 x^2+y^2+2zxy+x^2y^2\ \ge\ (1-z)(x^2+y^2).
\]
The norm boundary meets no grid line. The discriminant marks its middle cell, retaining the closed endpoint atom. Another control has a bilinear vanishing on a whole horizontal grid line and on a vertical exception. An affine control reverses signed endpoints and closure flags.

The geometric covering constant, its box factor, and its area variation are now explicit for the pinned chart. The full unequal-shift constant still needs the summatory totient progression and global tie and exceptional-chart pricing. The frozen score and signed-tail bounds stay fixed, and a concrete onset remains open.

## Replay

The proof, exact grid algorithm, inherited completion code and native controls run offline.

    python3 -B verify.py | diff -u ROOT_REPLAY.txt -
    sha256sum -c SHA256SUMS
