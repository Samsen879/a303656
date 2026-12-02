# Exact query complexity on degree p+1 p-adic disks

For every \(d\ge1\) and odd \(p\ge5\), the exact optimal query count on a disk of radii \(r_i=1\), at precision \(p^{p+2}\), is
\[
\boxed{\binom{p+1+d}{d}-\binom{d+1}{2}}.
\]
All \(\binom{p+1+d}{d}\) individual Newton coefficients are live. The saving is one query for each variable and one for each unordered pair of variables.

### General restriction blocks

Translation preserves the global integer-valued lattice, so write the disk substitution as \(x_i=q_i z_i\), where \(q_i=p^{r_i}\). First assume \(r_i\ge1\). Set \(h_i=(x_i^p-x_i)/p\). A basis of the full degree-\(\le p+1\) lattice consists of

- monomials \(x^\alpha\) with \(|\alpha|\le p+1\) and every \(\alpha_i<p\);
- \(h_i\) and \(x_jh_i\) for all \(i,j\), including \(i=j\).

Indeed, the integral Newton coefficients imply \(pf\) has integral Taylor coefficients, since \(|\alpha|\le p+1\) gives \(v_p(\alpha!)\le1\). The reduction of \(pf\) vanishes on \(\mathbb F_p^d\). Reducing it by \(x_i^p-x_i\) in each coordinate leaves a polynomial of separate degrees below \(p\) that vanishes on the grid. That remainder is zero. At total degree \(p+1\), the quotients in this reduction have degree at most one, giving the basis above.

Put \(\gamma_i=(q_i^p-q_i)/p\), so \(v_p(\gamma_i)=r_i-1\). The substitutions
\[
h_i\longmapsto q_i^p h_i(z)+\gamma_i z_i,\qquad
x_jh_i\longmapsto q_i^p q_j z_jh_i(z)+q_j\gamma_i z_i z_j
\]
show that every block is attached to a low monomial. The only collision is at \(z_i z_j\), where \(x_jh_i\) and \(x_i h_j\) share one low row. The complete Smith list is:

| Low monomial | Smith exponents of its block |
|---|---|
| \(z_i\) | \(r_i-1,\ pr_i+1\) |
| \(z_i^2\) | \(2r_i-1,\ (p+1)r_i+1\) |
| \(z_i z_j,\ i<j\) | \(r_i+r_j-1,\ \min(b,c),\ \max(b,c)+1\), with \(b=pr_i+r_j,\ c=r_i+pr_j\) |
| Any other low monomial \(z^\alpha\) | \(r\cdot\alpha\) |

For the mixed block, the diagonal valuations are \(r_i+r_j,b,c\), and both upper off-diagonal entries have valuation \(r_i+r_j-1\). The minimum valuation of a two-by-two minor is \(r_i+r_j-1+\min(b,c)\), attained by pairing the smaller high diagonal with the off-diagonal entry in the other high column. The determinant then gives the last exponent. This accounts for every collision in arbitrary dimension.

### Query count and different radii

The optimal number of queries is the number of Smith exponents below \(p+2\). At equal radii \(r_i=1\), all singleton and linear-block exponents pass, each square block loses one factor, and each mixed block loses one. This proves the boxed formula.

For arbitrary positive radii, let \(W\) count low monomials of weight \(r\cdot\alpha\le p+1\), and let \(E\) count the linear and quadratic monomials of weight exactly \(p+2\). If \(h\) radii equal one, the exact count is
\[
\boxed{W+E+h+\binom h2.}
\]
The \(E\) terms enter because the smallest exponent of those blocks is one less than the low monomial’s weight. The remaining active high factors come from radius-one linear blocks and pairs of radius-one axes.

### Independent \(p=5,d=3\) check

I computed Smith valuations directly from the **\(84\times84\) integer value matrix**
\[
E_{\alpha,\beta}=\prod_{i=1}^{3}\binom{a_i+5^{r_i}\alpha_i}{\beta_i},
\qquad |\alpha|,|\beta|\le6,\qquad a=(1,2,3).
\]
This check used minimum-valuation pivots and column clearing modulo \(5^{40}\), with every pivot valuation below 40. The value matrix has the same Smith factors as the restriction matrix by unit-triangular Newton differencing.

| Radii | Active factors below 7, from the direct matrix | Formula |
|---|---:|---:|
| \((1,1,1)\) | **78** | \(84-6\) |
| \((1,1,2)\) | **47** | \(44+0+2+1\) |
| \((1,2,3)\) | **22** | \(21+0+1+0\) |

For \((1,1,1)\), the full exponent histogram was \(0:4,\ 1:6,\ 3:10,\ 4:15,\ 5:18,\ 6:25,\ 7:6\). Thus the six missing queries correspond exactly to the three square blocks and three mixed blocks.

## Why the active Smith factors give the exact optimum

### Criterion for an arbitrary Taylor lattice

Write the source Taylor expansion at the disk center \(a\) as \(\sum_\beta c_\beta(x-a)^\beta\), and restrict to \(x_i=a_i+p^{r_i}z_i\). If the allowed Taylor vectors form a lattice \(\Lambda\), the disk Newton coefficient lattice is \(A=T\Lambda\), where
\[
(Tc)_\alpha
=\alpha!\sum_{\beta\ge\alpha}p^{r\cdot\beta}c_\beta
  \prod_i {\beta_i\brace\alpha_i}.
\]
Here the braces are Stirling numbers of the second kind. Assume \(A\subseteq\mathbb Z_p^D\) for a finite lower set \(D\). The condition applies to the transformed lattice as a whole, so it allows denominator cancellation and mixed Taylor constraints.

At precision \(p^k\), define the space of valid relation rows
\[
R_k=\{u\in\mathbb Z_p^D:\ u\cdot a\in p^k\mathbb Z_p
                         \text{ for every }a\in A\}.
\]
Let \(I_k\) be the set of Newton coordinates that are individually nonzero modulo \(p^k\) for some \(a\in A\). Then
\[
\boxed{
\begin{aligned}
\text{optimal query count}&=|D|-\dim_{\mathbb F_p}\overline{R_k},\\
\text{saving from the live-coordinate count}
&=\dim_{\mathbb F_p}
\frac{\overline{R_k}}{\langle e_\alpha:\alpha\notin I_k\rangle}.
\end{aligned}}
\]

To prove this, the functions killed by \(p\) in the output module have top-digit coefficient space
\[
S_k=\overline{p^{-(k-1)}(A\cap p^{k-1}\mathbb Z_p^D)}.
\]
One has \(\overline{R_k}=S_k^\perp\). In Smith coordinates, a lattice factor \(p^e\mathbb Z_p\) contributes to \(S_k\) precisely when \(e<k\), and a relation row must have zero reduction in exactly those positions. This also handles missing lattice directions. Every query gives at most one field digit on \(S_k\). Conversely, the literal Newton grid separates \(S_k\), so \(\dim S_k\) of its evaluations suffice. A nonzero kernel on the full output module would contain a nonzero element killed by \(p\). This proves optimality, including for adaptive queries along the zero-answer path.


This is a generic mathematical tool; it is not an extension to a new native project chart. Run `node verify.cjs` for four independently computed literal-grid checks.
