# Signed pair fusion for the fixed B=65 Kloosterman row

### Exact fusion on the physical row

Write \(w=w_0+Bj\) and \(w+d_i=B(j+D_i)\). Set \(A=cBh\), \(A'=cBh'\) modulo \(p\), where \(c=-4(BL)^{-2}\). On the certified distinct rows, \(A,A',A-A',A+A'\) are nonzero, the \(D_i\) are distinct, and \(j+D_i\ne0\) throughout the actual angular interval. Let \(b(j)\) be the original signed two-endpoint row weight.

For \(K(x)=p^{-1/2}S_p(1,x)\), put
\[
F(t)=e_p((A+A')/t)K(AA'/t^2)\quad(t\ne0),\qquad F(0)=0.
\]
The unitary Fourier transform of \(K(Ax)K(A'x)\) is \(F(t)-p^{-1/2}\). Indeed, after imposing \(A/u+A'/v=t\), use \(r=(A/u)/(A'/v)\). Completing the sum over \(r\ne0,-1\) inserts one term of value \(1\). At \(t=0\) the sum is \(-1\) because \(A\ne A'\). The constant Fourier term is therefore exactly \(-\mathbf1_{x=0}\) on inversion. It vanishes at every physical label \(x=j+D_i\).

Consequently the raw signed row pairing is exactly
\[
\frac1{p^2}\sum_{t_1,\dots,t_4\ne0}
  \left(\prod_i F(t_i)\right)e_p\!\left(\sum_iD_it_i\right)
  \sum_{j}b(j)e_p\!\left(j\sum_i t_i\right).
\tag{1}
\]
The prior reciprocal and central-line removals change the physical pairing by \(O(\|b\|_1/\sqrt p)\). Equation (1) is a signed identity with the actual endpoint factors.

### Signed cancellation on the six ratio tests

For any nonempty \(\Gamma\subset\mathbb F_p^\times\) of size \(m\), the contribution to (1) of
\[
t_j/t_i\in\Gamma\quad\text{for at least one }i<j
\]
is
\[
O\!\left(\|b\|_1
 \left[\frac m{\sqrt p}+\frac{m^2}{p}+\frac{m^3}{p^{3/2}}+\frac1p\right]\right).
\tag{2}
\]
Thus this part costs \(O(Wp^{-\varepsilon})\) on the usual normalized physical rectangle when \(m\le p^{1/2-\varepsilon}\).

To prove (2), apply inclusion–exclusion to the six ratio tests. In each connected component, retain a spanning tree, assign its ratios, and reject assignments failing the remaining edge tests. The signed sum for an allowed component is then a one-variable sum with entries \(t_i=r_i t\). Its phase is
\[
t\sum_i(j+D_i)r_i+\frac{A+A'}t\sum_i r_i^{-1}.
\]
The Kloosterman factors are independent across distinct \(r_i^2\), by the distinct-dilation result and pullback along the common map \(t\mapsto t^{-2}\). An odd multiplicity in any square class excludes a rank-one summand. When all multiplicities are even, the rank-one summands still have square-root cancellation unless both displayed phase coefficients vanish. These assertions give uniform \(O(\sqrt p)\) bounds in the stated cases. [Fouvry–Kowalski–Michel, *A study in sums of products*](https://arxiv.org/abs/1405.2293), [Deligne, *La conjecture de Weil II*](https://www.numdam.org/item/PMIHES_1980__52__137_0/)

For a pair with ratio \(+1\), the reciprocal coefficient is \(2(A+A')\ne0\). For ratio \(-1\), the linear coefficient is \(D_i-D_j\ne0\). A triple always has an odd class. For a four-vertex component, the only possible scalar terms have either one square class with two signs of each kind, or two antipodal pairs. In the latter case the linear equation fixes the ratio of the two scales from the two label gaps. These give only \(O(1)\) exceptional assignments per tree, with the \(O(p)\) bound. Counting the other tree assignments gives (2). This also locates the scalar terms at total frequency zero.

The unresolved part of (1) has all six ratios outside \(\Gamma\). The ratio estimate controls a sparse part of the frequency tuples, and I have no bound for the full signed row correlation or \(G(0)\).


## Reproduce

`python3 -B verify_fusion.py` gives exact signed character controls, including a scalar resonance and a broken-label veto. `python3 -B verify_physical.py` separately verifies both literal mod-216 phases, original determinant and endpoint controls. The finite test does not prove a numerical cancellation rate. The theorem controls only the specified sparse ratio block; the dense complement and full row correlation are not claimed.
