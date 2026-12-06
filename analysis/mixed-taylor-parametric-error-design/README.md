# Parametric exact fixed-grid error detection and correction counts

For every prime \(p\ge5\), take the degree-\(2p\) integer-valued polynomial lattice in two variables, radii \((1,p-1)\), and precision \(p^{p-1}\). The exact minimum for error-free reconstruction is \(p+2\) queries. **One erasure or detection of one arbitrary bad answer requires \(2p\) fixed queries, and correction of one bad answer requires \(3p\).** Thus the redundancy needed for detection is \(p-2\), compared with one spare query in the \(p=3\) example.

More generally, on the literal grid \(G=\{(x,y)\in\mathbb N^2:x+y\le2p\}\), the exact number of distinct queries needed for distance at least \(\delta\) is \(p\delta\) for \(2\le\delta\le p+4\). The full grid has distance \(p+4\). A grid node represents the physical point \(a+(px,p^{p-1}y)\).

## Exact code at this precision

Put \(s=p-1\) and work at center zero, since translation acts invertibly on the source lattice. With \(h_i=(X_i^p-X_i)/p\), the saturated basis consists of \(X^\beta h_1^{q_1}h_2^{q_2}\), indexed by \(\gamma=\beta+pq\) with \(0\le\beta_i<p\) and \(|\gamma|\le2p\). Indeed, these are integer-valued, and their leading coefficients have the same \(p\)-valuations as the tensor binomial basis. The triangular change of basis has unit diagonal.

Modulo \(p^s\),
\[
h_1(px)\equiv -x,\qquad h_2(p^s y)\equiv -p^{s-1}y.
\]
The exact restricted image is
\[
\left\{
 A_0+A_1x+A_2x^2+\sum_{m=3}^{p-1}p^{m-1}A_mx^m
       +p^{s-1}(B+Cx)y
\right\}.
\]
Here the coefficients can range independently over \(\mathbb Z_p\). The first three generators come from \(1,h_1,h_1^2\). The higher \(x\)-powers come from \(X_1^{m-1}h_1\). The slopes come from \(h_2,h_1h_2\). A positive-degree monomial multiplier of \(h_2\) contributes an additional \(p\), and \(h_2^2\) vanishes. Ordinary monomials containing \(X_2\) also vanish. These observations account for every basis element. Evaluation at \(x=0,\ldots,p-1,\ y=0\) has unit Vandermonde determinant on the \(x\)-coefficients, and two \(y\)-differences recover the slopes.

Consequently, after dividing the subgroup killed by \(p\) by \(p^{s-1}\), its exact field-function code is
\[
\boxed{\qquad a_i+(b+ci)y,\qquad i=x\bmod p,\quad
a_i,b,c\in\mathbb F_p .\qquad}
\]
The intercepts vary independently by residue class. The slopes share one affine function of \(i\), so a nonzero slope vector has at least \(p-1\) nonzero entries.

## Sharp query counts and literal nodes

Minimum distance can be tested on the subgroup killed by \(p\). Multiplying a nonzero module element by its last nonzero power of \(p\) only shrinks its evaluation support. Distance at least \(\delta\) therefore means every nonzero word in the displayed field code has weight at least \(\delta\).

Each residue-class indicator is a word in that code. Every class of \(x\bmod p\) must therefore receive at least \(\delta\) queries, giving the lower bound \(p\delta\). The class \(x\equiv p-1\pmod p\) has only \(p+4\) grid points. Its two possible coordinates \(x=p-1,2p-1\) give \(p+2\) and \(2\) points, respectively.

To attain the lower bound, for each \(0\le i<p\) take
\[
(i,y),\quad 0\le y<\min(\delta,p+2),
\]
and, when \(\delta>p+2\), also take
\[
(i+p,y),\quad 0\le y<\delta-(p+2).
\]
The first group satisfies \(i+y\le(p-1)+(p+1)=2p\). The second satisfies \(i+p+y\le(2p-1)+1=2p\). Each class has exactly \(\delta\) queries.

If the slopes vanish, a nonzero intercept gives at least \(\delta\) nonzero answers. Otherwise at least \(p-1\) classes have nonzero slope, and each such class can vanish on only one residue of \(y\bmod p\). For \(\delta\le p\) that residue occurs at most once per class, giving weight at least \((p-1)(\delta-1)\ge\delta\). For \(\delta>p\) it occurs at most three times, giving at least \((p-1)(\delta-3)\ge\delta\). An indicator attains equality in the distance bound. For error-free reconstruction, the \(p\) nodes \((i,0)\) and two more nodes \((0,1),(1,1)\) suffice, and the field-code dimension \(p+2\) proves optimality.

## \(p=5\) literal-grid check

At center \((1,2)\), I checked the full \(66\times66\) tensor-binomial value matrix modulo \(625\). Its active Smith exponents were \(0,0,0,2,3,3,3\). Every single-row deletion from the 10-node design and every two-row deletion from the 15-node design preserved the full image size. The 45-node distance-nine design attained the full grid's distance.

This shorter standard-library replay checks literal feasibility and exhausts the exact field-code distance. At fixed slopes the intercepts minimize independently.




The minima are for fixed query designs with distinct literal nodes.
Extends the fixed numerical example in #1394 to odd primes p≥5 with radii (1,p−1) and precision p^(p−1).
