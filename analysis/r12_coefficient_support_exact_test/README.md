# A finite test for original coefficient certificate support and its residue-function gap

There is an exact terminating linear-algebra test for certificate support, even with arbitrary polynomial multipliers. It also separates **coefficient identities** from **identities on actual residues**. Those notions can have different minimum support. On a new native region of chart \(\alpha=2\), I verified that two residual rows are necessary and sufficient for a coefficient certificate, with first nonzero constant \(11^9\bmod 11^{10}\).

### The test

Fix \(R=\mathbb Z/p^L\mathbb Z\) and a subset \(S\) of the original rows. Write \(G_i(Y)\) for their restrictions to the regular graph, using integral polynomial jets modulo \(p^L\). Regular rows used to define the graph are available for the original-coordinate correction. To count those rows toward support too, apply the test to the ambient original polynomials on the specified coordinate region.

For multiplier degree at most \(D\), form a matrix \(M_D\) whose columns are the coefficient vectors of \(Y^\beta G_i\), for \(i\in S\) and \(|\beta|\le D\). Let \(e\) be the coefficient vector of \(1\). Smith elimination over \(R\) gives an exact threshold. If \(U\) is the accumulated row operation and the diagonal valuations are \(a_j\), with \(a_j=L\) on zero rows, then
\[
\boxed{\quad
p^h e\in\operatorname{im}M_D
\iff
h\ge \max_j\{0,a_j-v_p((Ue)_j)\}.
\quad}
\]
Here \(v_p(0)=L\). Threshold \(L\) means that only the zero constant is certified.

There is also an exact precision test. If a row \(G_i\) is known only modulo \(p^{k_i}\), and the unknown coefficient errors are independent and may include the constant coefficient, a fixed multiplier is valid for **every** completion precisely when it is divisible coefficientwise by \(p^{L-k_i}\). Sufficiency follows by multiplication. Necessity follows by changing just that row’s constant by \(p^{k_i}\). Scale its matrix columns by \(p^{L-k_i}\) to impose this requirement.

For **unrestricted polynomial degree**, use two finite matrix tests in parallel:

- Increase \(D\) in the coefficient matrix to certify membership.
- Reduce modulo the monic polynomials \(Y_j^{N+N!}-Y_j^N\) in all variables. In this finite free \(R\)-module, use columns for products of each \(G_i\) with every basis monomial. A rejection in this quotient certifies nonmembership in the original polynomial ideal.

The second test eventually detects every nonmember. If \(c\ne0\) in \(B=R[Y]/(G_i:i\in S)\), take a maximal ideal \(\mathfrak m\) containing \(\operatorname{Ann}(c)\). Then \(c\) survives in \(B_{\mathfrak m}\). By Krull intersection it survives in some \(B/\mathfrak m^n\). That quotient is finite, since its residue field is finite and the successive quotients of the \(\mathfrak m\)-filtration are finite-dimensional over it. In a ring with at most \(N\) elements, powers of any element have entered a cycle by exponent \(N\), and the period divides \(N!\). The finite-ring witness therefore factors through one of the monic quotients above. This proves termination, though the general quotients can be large. [Krull intersection](https://stacks.math.columbia.edu/tag/00IP) · [Finite residue fields for finite-type algebras over a finite field](https://stacks.math.columbia.edu/tag/00FV)

For identities **on actual residues**, use evaluation columns instead. Every integral polynomial function on \(R^d\) has a representative with each exponent below \(|R|\), by monic reduction using \(\prod_{a\in R}(Y_j-a)\). Evaluating the resulting columns on \(R^d\) gives a single exact finite matrix for that notion of support.

### A minimum-support criterion and an original norm example

There is a simpler exact test for a singleton. For a nonzero row \(G=p^v g\), take \(v\) to be its coefficient content valuation. Then the row alone generates a nonzero constant **if and only if** \(g\bmod p\) is a nonzero constant polynomial. Indeed, the first nonzero digit of a product is the product of the two first nonzero digits in the domain \(\mathbf F_p[Y]\). Conversely, a constant unit modulo \(p\) lifts to a polynomial unit modulo \(p^{L-v}\). Thus a two-row certificate plus this singleton test proves minimum support two without locating any actual zeros. For larger support bounds, a finite \(R\)-algebra in which a smaller row subset vanishes and the proposed constant survives gives a rigorous exclusion of that subset.

Here is a direct original-equation example at \(p=3\). Fix \(x_0\equiv1,\ x\equiv0\pmod9\), and use the gauge and two norm rows
\[
F_0=x_0-1,\qquad
F_1=(9x)^2+(81x_0)^2,\qquad
F_2=(x^2)^2+(81x_0)^2.
\]
On the graph \(x_0=1,\ x=9Y\), the norm rows are \(3^8(1+Y^2)\) and \(3^8(1+Y^4)\). Neither normalized row has an actual zero modulo \(3\). Both are nonconstant polynomials modulo \(3\), so neither alone can certify any nonzero constant coefficientwise modulo \(3^{10}\). Constant multipliers on both rows also fail, because the \(Y^2\) and \(Y^4\) coefficients force them both to vanish modulo \(9\). Variable multipliers give the exact original identity
\[
(1-Y^2)F_1+F_2-3^8(2-Y^2)(x_0+1)F_0=2\cdot3^8.
\]
On the specified original congruence region, the correction term is already zero modulo \(3^{10}\). Thus the minimum coefficient support is two original rows. On actual residues, \((1+Y^2)^5F_1\equiv3^8\pmod{3^{10}}\), so support one suffices there.

I checked the normalized Smith thresholds for multiplier degrees \(0,1,2\), obtaining \(2,2,0\) modulo \(9\), and enumerated the original counts at levels \(8,9,10\), obtaining \(729,0,0\).

The exact original norm control is in `norm_support_toy.py`.

### Independent native check

I used chart \(\alpha=2\) of #223, with \(w=(10,0)\) and raw \((\eta_0,\eta_1)\equiv(8,6)\pmod{11}\). On its regular graph the 56 coefficient nodes give
\[
F_{29}-55F_{27}\equiv11^9\pmod{11^{10}}.
\]
For original residual rows \(14,15,26,27,28,29,30,31\), the content valuations and the valuations of the nonconstant parts are both
\[
(7,8,8,8,9,9,10,10),
\]
with \(10\) denoting zero at the working precision. Thus each nonzero row has nonconstant leading reduction. The singleton criterion rules out **all** integral polynomial multipliers on one residual row. Rows \(27,29\) give minimum support two.

The selected fibre \((U,V,A,B,Z)=(1,0,1,0,(0,0,0,0,2))\) has rank-three ninth-digit matrix and original ninth-digit origin \((7,1,7,0,0,0,0)\). I re-evaluated all 33 original equations modulo \(11^9\). The original root hashes to `63ac0685784cd696647c08e933474561f9ccf960a222f7216b29c159ac0d92ba`. Its existence rules out any constant of smaller valuation in the row ideal. The fibre has \(11^4\) compatible digits of weight \(11^{27}\) at layer nine and zero lifts at layer ten. [#223 chart](https://github.com/Samsen879/a303656/tree/d6d73bc88556c338a2cb0a2f2d46f4b102468f7c/analysis/r11_eighth_rankzero_template) · [Frozen original evaluator](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

To reproduce the native coefficient check with the previous `row_ideal.py` graph solver, set `X = parent(2)`, use `inverse(1,0,1,0,(0,0,0,0,2))`, and replace the fixed head by `(8,6)`. Keep the same 56 weighted Newton nodes. For each row, take the minimum valuation of its node values and separately the minimum valuation of their differences from the zero-node value. The interpolation matrix has unit diagonal, so these are exactly the two coefficient valuations used above. Use the same 36-node `D` reconstruction with the new `a` to reproduce the ninth-layer root. The native result concerns this chart region and selected fibre.

### Replay and scope

Run `python3 -B norm_support_toy.py` for the direct original count. For the native check place the frozen #217, #219, and #223 sources side by side (the same exact refs used in #261) and run `python3 -B row_ideal_alpha2.py frozen`. This rebuilds the separate \(\alpha=2\) parent; its 56 evaluations check the polynomial coefficient valuations and its 36-node fibre checks the raw ninth-level origin.

The unrestricted test is deliberately a decidability result, not a practical small degree cutoff: positive certificates are enumerated by degree, a negative answer is certified in one finite quotient distinguishing the constant. The monic quotients used here do not assert that every coefficient identity can be decided by looking only at the base ring \(R\)'s own points. In the actual-residue test the chosen polynomial representative need only agree upon evaluation, so the monic product of all linear terms over \(R\) suffices for the bound. The two support notions remain separate.
