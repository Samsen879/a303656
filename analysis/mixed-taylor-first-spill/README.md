# Equal-radius restriction through the first high-coordinate spill

At equal radius \(1\), the first spill at degree \(2p-1\) replaces **one block per variable**. The new column \(x_i^{p-1}h_i\), where \(h_i=(x_i^p-x_i)/p\), joins the existing block for \(z_i,h_i\). The replacement block has Smith exponents **\((0,p,2p)\)**. Every other collision still attaches to a single low monomial.

### Full block rule

Let \(p\le D\le 2p-1\), and restrict the total-degree-\(\le D\) globally integer-valued lattice by \(x=a+pz\). Translation preserves the lattice, so the block calculation can use \(a=0\). A basis consists of the low monomials \(x^\alpha\) with every \(\alpha_i<p\), and the high elements \(x^\beta h_i\) with \(|\beta|\le D-p\).

Indeed, \(v_p(\alpha!)\le1\) throughout this degree range, so \(pf\) has integral coefficients. Its reduction vanishes on the field grid. Reducing by \(x_i^p-x_i\) leaves a grid-vanishing polynomial of separate degrees below \(p\), hence zero. The corresponding quotients have total degree at most \(D-p\). The high basis elements have distinct leading monomials because a monomial of degree below \(2p\) has at most one coordinate exponent at least \(p\).

Under dilation,
\[
x^\beta h_i\longmapsto p^{p+|\beta|}z^\beta h_i(z)
  +p^{|\beta|}(p^{p-1}-1)z^{\beta+e_i}.
\]
For an ordinary low monomial \(z^\alpha\) with \(1\le m=|\alpha|\le D-p+1\) and support size \(t\), the \(t\) high columns meeting it give the exponents
\[
m-1,\quad \underbrace{p+m-1,\ldots,p+m-1}_{t-1},\quad p+m.
\]
Indeed, for \(1\le j\le t\), the minimum valuation of a \(j\)-minor is \(m-1+(j-1)(p+m-1)\), attained using the low row and \(j-1\) high rows. The determinant gives the last exponent. Unattached low monomials have exponent \(|\alpha|\).

### The endpoint replacement

At \(D=2p-1\), the only time \(\beta+e_i\) ceases to be low is \(\beta=(p-1)e_i\). Its correction lands on \(z_i^p=z_i+ph_i(z)\). Write \(A=p^{p-1}-1\). On the ordered basis \(z_i,h_i,z_i^{p-1}h_i\), subtraction of \(p^{p-1}\) times the second column from the third gives
\[
\begin{pmatrix}
p&A&0\\
0&p^p&-p^p\\
0&0&p^{2p-1}
\end{pmatrix}.
\]
The minima for entries, two-by-two minors, and the determinant are \(0,p,3p\). The first two are attained by \(A\) and \(-Ap^p\). Taking successive differences gives \((0,p,2p)\). Different axes give disjoint replacement blocks, and the ordinary rule still applies to every non-pure degree-\(p\) monomial.

Two exact reconstruction consequences at the endpoint are:

- Modulo \(p^{p+1}\), the optimum is \(\binom{p+d}{d}\) queries. The spill activates one extra factor per axis, so the optimum rises by exactly \(d\) from degree \(2p-2\).
- Modulo \(p^{2p}\), the optimum is \(\binom{2p-1+d}{d}-\binom{p+d-1}{d-1}\). Exactly one factor is inactive for every degree-\(p\) monomial, with the pure powers accounted for by the replacement blocks.

### Direct matrix checks

I checked **31 literal value matrices** with entries
\[
E_{\alpha,\beta}=\prod_i\binom{i+p\alpha_i}{\beta_i},
\qquad |\alpha|,|\beta|\le D,
\]
using minimum-valuation pivot elimination modulo \(p^{40}\). The checks covered \(p=2,3,5\), dimensions \(1,2,3\), and every \(D=p,\ldots,2p-1\), plus \(p=7,d=2,D=13\). Every full Smith list agreed. Newton differencing is unit triangular, so these value matrices test the same restriction invariant.

| \(p,d\) | Endpoint matrix size | Active modulo \(p^{p+1}\) | Active modulo \(p^{2p}\) |
|---|---:|---:|---:|
| \(2,3\) | 20 | 10 | 14 |
| \(3,3\) | 56 | 20 | 46 |
| \(5,3\) | 220 | 56 | 199 |
| \(7,2\) | 105 | 36 | 97 |
Run `node verify.cjs` to compare complete Smith histograms against direct exact value-grid elimination, not block-derived values. Extension of #1379; no new native project claim.
