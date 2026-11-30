# Sharp factorial-weighted Newton stencils and optimal Smith query counts

## Exact coefficient stencils

The sharp cutoff is a **lower set of Newton multi-indices**. Its shape depends on the coefficient lattice as well as the radius of the disk. In particular, integer-valuedness alone allows factorial denominators, which can keep high-degree terms visible at low precision.

### Sharp weighted node bound

Write a residue disk as \(x_i=a_i+p^{r_i}z_i\) and put
\[
F(z)=f(a+p^rz)=\sum_{\alpha\in D} b_\alpha\binom z\alpha,
\qquad
\binom z\alpha=\prod_i\binom{z_i}{\alpha_i},
\]
where \(D\) is a finite lower set, meaning it is closed under decreasing coordinates. An integer-valued polynomial on the disk has \(b_\alpha\in\mathbb Z_p\), since \(b_\alpha=\Delta^\alpha F(0)\).

Suppose the coefficient lattice is specified by **independent** bounds \(v_p(b_\alpha)\ge w(\alpha)\), with \(w\ge0\) nondecreasing in each coordinate. To reconstruct \(F\bmod p^k\) as a function, the sharp node count is
\[
\boxed{\quad |L_k|,\qquad L_k=\{\alpha\in D:w(\alpha)<k\}.\quad}
\]
The nodes are the literal \(z=\alpha\) for \(\alpha\in L_k\). This lower set contains all the nodes needed to compute its Newton coefficients by finite differences. All other terms vanish modulo \(p^k\).

The count is minimal even if one can choose other evaluation points. Consider the subspace of permitted functions
\[
p^{k-1}\sum_{\alpha\in L_k}c_\alpha\binom z\alpha\pmod{p^k},
\qquad c_\alpha\in\mathbb F_p.
\]
Its dimension is \(|L_k|\) by triangular evaluation on the Newton grid. Each query supplies at most one field digit on this subspace. With fewer queries, a nonzero function can agree with zero at every queried point.

For **integral Taylor coefficients in the original coordinates**, the exact weight is
\[
w(\alpha)=\sum_i r_i\alpha_i+v_p(\alpha!),\qquad
\alpha!=\prod_i\alpha_i!.
\]
Indeed, the integral polynomials
\[
\prod_i\prod_{j=0}^{\alpha_i-1}(x_i-a_i-p^{r_i}j)
\]
are a triangular monic basis on \(D\). On the disk, each becomes \(p^{\sum_i r_i\alpha_i}\alpha!\binom z\alpha\). This proves independence of the bounds and sharpness for this lattice. For general integer-valued polynomials on the disk, the unrestricted normalized Newton lattice instead has \(w=0\).

### Exact cutoff for globally integer-valued inputs

There is also a sharp **coefficient cutoff** when \(f\) is integer-valued on all of \(\mathbb Z_p^n\) with degree support in \(D\). Define
\[
P_\alpha(T)=\prod_i\bigl((1+T_i)^{p^{r_i}}-1\bigr)^{\alpha_i},
\qquad
w_D(\alpha)=\min_{\beta\in D}v_p([T^\beta]P_\alpha),
\]
using \(v_p(0)=\infty\). Then \(w_D(\alpha)\) is the exact worst-case valuation of \(b_\alpha\) after restriction to the disk. Consequently, \(\{\alpha:w_D(\alpha)<k\}\) is a sufficient Newton stencil, and every coefficient it retains can be nonzero modulo \(p^k\) for some permitted input.

For the proof, apply the disk finite difference to a global basis element:
\[
\Delta^\alpha_z\binom{a+p^rz}{\beta}\Big|_{z=0}
=[T^\beta]\left(\prod_i(1+T_i)^{a_i}\right)P_\alpha(T).
\]
Multiplication by the prefactor and its inverse is integral on coefficients truncated to the lower set \(D\). Thus it preserves their minimum valuation. A single global binomial basis element attains that minimum. Increasing \(\alpha\) multiplies \(P_\alpha\) by integral polynomials, so the retained set is again lower. This sharpness concerns which coefficients can be dropped uniformly. Relations among the surviving coefficients can still reduce the number of queries for the restricted global lattice.

### Factorial depth and a finite failure control

Value interpolation uses finite differences without dividing by factorials. Recovering a **monomial coefficient** is a different precision requirement. For a univariate polynomial of degree at most \(n\), the coefficient of \(z^n\) is \(b_n/n!\). Recovering it modulo \(p^k\) can require values modulo \(p^{k+v_p(n!)}\). This is sharp: \(0\) and \(p^{k+v_p(n!)-1}\binom zn\) agree at every point one digit below that precision, but their leading coefficients differ modulo \(p^k\).

For a finite counterexample at \(p=11\), take
\[
f(x,y)=\binom{x}{121}\binom{y}{11},\qquad (x,y)=(11z,11w).
\]
Every nonnegative Newton node of total degree less than \(12\) gives zero: either \(z<11\) or \(w=0\). Yet the node \((z,w)=(11,1)\) gives \(1\). More precisely, coefficient extraction from \((1+T)^{11z}\equiv(1+T^{11})^z\bmod11\) shows that on this disk
\[
f(11z,11w)\equiv \binom z{11}\,w\pmod{11}.
\]
The first surviving Newton term has index \((11,1)\). A low total-degree truncation inferred from disk radius and output precision alone therefore misses a genuine value modulo \(11\).
## Exact minimum query count

The exact optimal query count is the **number of active Smith factors** of the restricted Newton lattice. This gives a smaller count than the retained-coefficient stencil in a concrete case at \(p=11\).

### Query-count theorem

Let \(f\) range over globally integer-valued polynomials with degree support in a finite lower set \(D\). Restrict to the disk \(x_i=a_i+p^{r_i}z_i\), and let \(M_k\) be the module of resulting functions modulo \(p^k\). If the restriction matrix in the source and disk Newton bases has Smith factors \(p^{e_1},\ldots,p^{e_n}\), then the optimal number of value queries modulo \(p^k\) is
\[
\boxed{\#\{i:e_i<k\}.}
\]
The optimum holds even for adaptive queries, and a subset of the literal Newton nodes attains it.

Indeed, Newton coefficients modulo \(p^k\) determine the function and are determined by the full Newton grid. Thus \(M_k\) has one cyclic summand of order \(p^{k-e_i}\) for each \(e_i<k\). Its subgroup \(M_k[p]\) of elements killed by \(p\) has dimension \(d=\#\{i:e_i<k\}\) over \(\mathbb F_p\). Every value query supplies at most one field digit on this subgroup, since its values lie in \(p^{k-1}\mathbb Z/p^k\mathbb Z\). Fewer than \(d\) queries along the zero-answer path leave a nonzero function indistinguishable from zero.

For the upper bound, the full Newton grid separates \(M_k[p]\). Select \(d\) evaluations whose restrictions form a basis of its dual. They also separate \(M_k\), since any nonzero kernel in a finite \(p\)-group contains a nonzero element killed by \(p\).

### Explicit factors at the first factorial threshold

In one variable, restrict to \(a+p^r\mathbb Z_p\) with \(r\ge1\), and allow degree at most \(p\). Translation by \(a\) preserves the global integer-valued lattice, so take \(a=0\) and write \(q=p^r\). The Smith exponents are
\[
\boxed{0,\ r-1,\ 2r,\ 3r,\ldots,(p-1)r,\ pr+1.}
\]

To compute them, use \(1,x,\ldots,x^{p-1},\binom{x}{p}\) as the source basis and the corresponding basis in \(z\) on the disk. The lower-degree columns are diagonal, with entries \(q^j\). Write
\[
(X)_{\underline p}=X^p+\sum_{j=1}^{p-1}c_jX^j.
\]
Modulo \(p\) this is \(X^p-X\), so \(c_1\) is a unit and \(p\mid c_j\) for \(2\le j<p\). The last column, from \(\binom{qz}{p}\), has top-degree entry \(q^p\) in the binomial basis and lower entries \(c_j(q^j-q^p)/p!\). For \(j\ge2\), the latter can be cleared by the \(q^j\) columns. The remaining block in degrees \(1,p\) is
\[
\begin{pmatrix}q&c_1(q-q^p)/p!\\0&q^p\end{pmatrix}.
\]
Its minimum entry valuation is \(r-1\) and its determinant valuation is \(r(p+1)\), giving exponents \(r-1\) and \(pr+1\).

For rectangular multivariate degree bounds, restriction matrices tensor together, so the Smith exponents are all sums of the one-variable exponents. This gives explicit optimal counts whenever each coordinate degree bound is at most \(p\). For a bound \(D_i<p\), the corresponding list is \(0,r_i,\ldots,D_i r_i\), since all relevant factorials are units.

### Sharp dependence at \(p=11\)

Take degree at most \(11\), the disk \(11\mathbb Z_{11}\), and output precision \(11^{12}\). All **12** disk Newton coefficients can individually be nonzero at this precision. For degrees below 11, this follows by restricting the monomials \(x^j\). For degree 11, the restriction of \(\binom{x}{11}\) has top Newton coefficient \(11^{11}\).

Yet **exactly 11 queries suffice**. Write \(b_j=\Delta^j f(11z)|_{z=0}\). If \(c\) is the source coefficient of \(\binom{x}{11}\), then
\[
b_1\equiv c\pmod{11},
\qquad b_{11}=11^{11}c,
\qquad
b_{11}\equiv11^{11}b_1\pmod{11^{12}}.
\]
The first relation follows by evaluating at \(x=0,11\), since the lower-degree integral polynomial contributes a difference divisible by 11. The nodes \(z=0,\ldots,10\) therefore recover \(b_0,\ldots,b_{10}\) and, by the displayed dependence, \(b_{11}\). The Smith exponents are \(0,0,2,3,\ldots,10,12\), so the 11-query count is optimal. This is a literal case where every retained coefficient is individually live and the joint coefficient lattice still saves a query.
## Explicit Smith exponents through degree 2p−1

Let \(D=p+d\), with \(0\le d\le p-1\), and restrict globally integer-valued polynomials of degree at most \(D\) to \(a+p^r\mathbb Z_p\), \(r\ge1\). The Smith exponents are as follows, with repetitions retained.

- For \(0\le d\le p-2\),
  \[
  \boxed{\{0\}\ \cup\ \{ri:d+2\le i\le p-1\}\
  \cup\ \bigcup_{j=0}^{d}\{r(j+1)-1,\ r(p+j)+1\}.}
  \]
- At \(D=2p-1\),
  \[
  \boxed{\{0\}\ \cup\ \{ri-1:1\le i\le p-1\}\
  \cup\ \{rp\}\ \cup\ \{rj+1:p+1\le j\le2p-1\}.}
  \]

The endpoint changes an existing factor: the exponent \(rp+1\) drops to \(rp\).

### Lattice and block calculation

Translation preserves the global integer-valued lattice, so take \(a=0\) and put \(q=p^r\). In this degree range, the integral Newton coefficients imply \(pf\in\mathbb Z_p[x]\), since every \(j!\) with \(j\le D\) has \(p\)-valuation at most one. Integer-valuedness forces \(pf\bmod p\) to vanish on \(\mathbb F_p\), hence to be divisible by \(x^p-x\). Conversely, this divisibility suffices. It gives the lattice basis
\[
1,x,\ldots,x^{p-1},\qquad
h_j(x)=\frac{x^{p+j}-x^{j+1}}p,\quad 0\le j\le d.
\]
The basis spans because \(x^{p+j}=ph_j+x^{j+1}\), with \(x^p=ph_0+x\) handling the last index.

Under \(x=qz\),
\[
h_j(qz)=q^{p+j}h_j(z)+\frac{q^{p+j}-q^{j+1}}p\,z^{j+1}.
\]
For \(j\le p-2\), this makes a separate block on \(z^{j+1},h_j(z)\). Its minimum entry valuation is \(r(j+1)-1\), and its determinant has valuation \(r(p+2j+1)\). The two exponents are therefore \(r(j+1)-1\) and \(r(p+j)+1\). Unpaired monomials give the remaining diagonal factors.

At \(j=p-1\), the correction involves \(z^p=ph_0(z)+z\), joining the blocks for \(z,h_0,h_{p-1}\). Put \(A=(q^p-q)/p\). Subtract \(q^{p-1}\) times the \(h_0\) column from the \(h_{p-1}\) column to obtain
\[
\begin{pmatrix}
q&A&0\\
0&q^p&-q^p\\
0&0&q^{2p-1}
\end{pmatrix}.
\]
The minimum valuations of entries, two-by-two minors, and the determinant are \(r-1,\ r(p+1)-1,\ 3pr\), respectively. The first two minima are attained by \(A\) and \(-Aq^p\). Taking successive differences gives the three exponents \(r-1,\ rp,\ r(2p-1)+1\).

### Independent finite checks

I checked **84 direct value matrices** \(\bigl[\binom{a+p^r i}{j}\bigr]_{0\le i,j\le D}\), covering \(p=2,3,5,11\), \(r=1,2\), \(a=0,1\), and every degree in the stated range. Converting those value matrices to disk Newton coefficients is an integral unit-triangular finite-difference operation, so the matrices have the same Smith factors.

For \(p=11,\ r=1\), the checks give:

| Degree bound | Smith exponents | Optimal queries modulo \(11^{12}\) |
|---|---|---:|
| \(20\) | \(0,0,1,\ldots,9,12,\ldots,21\) | 11 |
| \(21\) | \(0,0,1,\ldots,9,11,13,\ldots,22\) | 12 |

The query counts are the numbers of exponents below \(12\). More generally, at precision \(p^{rp+1}\), the endpoint raises the optimum from \(p\) to \(p+1\). At \(D=2p-1\), the restriction modulo this precision lies in the disk Newton lattice of degree at most \(p\), so the literal nodes \(z=0,\ldots,p\) attain the new optimum.

Replays: `python3 -I -S -B verify.py` for exact finite differences and the high-degree counterexample, and `python3 -I -B verify-smith.py` with SymPy for the Smith controls. The results concern a standalone coefficient lattice; native chart use requires a separate comparison of its source polynomial lattice.
