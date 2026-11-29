**Square-level terms can be grouped exactly on squarefree exponent periods, even when other rows read the extra digit.** A single free axis suffices for a \(1/p\) fold. If both axes are fixed, the square hit is a literal \(0/1\) value on the shared cell. The resulting finite-box error uses the squarefree periods and gains a factor \(1/\operatorname{ord}_r(5)\) from counting only cells that can hit the radical \(r\).

The native controls show both effects. Row 71 reads the 7-digit on the 3-axis, yet folding at 7 is exact because the 5-axis remains free. Row 43 reads both axes. Folding at 7 there erases a genuine phase contrast of \(1/2808115\) in the optimized normalized coefficient.

## Exact grouped-square theorem

Fix one tuple \(\mathbf a\) of endpoint-legal deterministic rows at any finite depths. Let \(g_{\mathbf a}(h)\in\{0,1\}\) be their joint survivor indicator for \(h=3^c+5^d\). Let \(L_3,L_5\) be their eventual exponent periods. For an outer inert prime \(p\), the normalized survival weight is
\[
1+\alpha_p\mathbf1_{p\mid H-h}+\beta_p\mathbf1_{p^2\mid H-h},
\qquad
\alpha_p=\frac{p-2}{p^2-2p+2},\quad
\beta_p=\frac1{p^2-2p+2}.
\]
Group its product expansion by the squarefree radical \(r\). The group for \(r\) is
\[
g_{\mathbf a}(h)\mathbf1_{r\mid H-h}
\prod_{p\mid r}\bigl(\alpha_p+\beta_p\mathbf1_{p^2\mid H-h}\bigr).
\]

Use the core periods
\[
N_b(r)=\operatorname{lcm}\bigl(L_b,\operatorname{ord}^{\rm ev}_r b\bigr)
\qquad(b=3,5).
\]
Start beyond the initial nonunit segment, so any 3-power read at the prime 3 has settled to zero. On a core cell \((c_0,d_0)\), write \(c=c_0+N_3X,\ d=d_0+N_5Y\). Discard cells that fail the \(r\)-divisibility or deterministic tests. For each \(p\mid r\), the remaining square test is exactly
\[
U_pX+V_pY=W_p\pmod p,
\]
where
\[
U_p=\frac{3^{c_0+N_3}-3^{c_0}}p,\quad
V_p=\frac{5^{d_0+N_5}-5^{d_0}}p,\quad
W_p=\frac{H-3^{c_0}-5^{d_0}}p
\pmod p .
\]
These quotients can be computed from residues modulo \(p^2\). The identity follows from the binomial formula on unit axes and eventual zero on a nonunit axis.

Set \(\rho_p=1/p\) when \((U_p,V_p)\ne(0,0)\). Otherwise set \(\rho_p=\mathbf1_{W_p=0}\). Conditional on the core cell, the offset pairs modulo distinct primes are independent by exponent CRT. **Thus the exact periodic weight of the whole group on the cell is**
\[
\prod_{p\mid r}(\alpha_p+\beta_p\rho_p).
\]
This evaluates all square flags together, using \(O(\omega(r))\) work per retained cell. In particular it handles a shared digit by testing the actual square residue. One keeps the same tuple \(\mathbf a\) for every group and minimizes only after summing the groups.

## Finite-box bound and growing-panel consequence

In a finite core cell, any subset of square flags gives a system of the displayed linear equations. Solve each equation for \(X\) when \(U_p\ne0\), and for \(Y\) otherwise when \(V_p\ne0\). Constant contradictions give zero. CRT combines the remaining system into
\[
X\equiv a+bY\pmod A,\qquad Y\equiv z\pmod B .
\]
With \(n_c,n_d\) consecutive offsets on the two axes, its count is \(n_cn_d/(AB)\) with absolute error at most \(n_c/A+n_d/B+1\). The exact count also follows from two Euclidean floor sums along \(Y=z+Bj\), implemented below.

Let \(C',D\) be the exponent box lengths after the nonunit segment, and suppose \(N_3(r)\le C'\), \(N_5(r)\le D\). Set
\[
w(r)=\prod_{p\mid r}(\alpha_p+\beta_p),\qquad O_r=\operatorname{ord}_r(5),\quad O_1=1 .
\]
For each core \(c\)-residue, the low condition gives at most one \(d\)-class modulo \(O_r\). There are at most \(N_3N_5/O_r\) retained cells. Comparing the offset counts in those cells to uniform occupancy, and summing the nonnegative flag coefficients, gives the following **absolute error in the normalized box mean for the whole radical group**:
\[
\boxed{\displaystyle
4\,\frac{w(r)}{O_r}
   \left(\frac{N_3(r)}{C'}+\frac{N_5(r)}D\right).}
\]
Indeed, on a cell each offset length differs from \(C'/N_3\) or \(D/N_5\) by less than one. The joint-remainder error and the occupancy error together are at most \(2C'/N_3+2D/N_5+4\), which is bounded by \(4(C'/N_3+D/N_5)\) under the stated conditions.

Since \(N_b(r)\le L_br\), summing through radical cutoff \(T\) bounds the period error by
\[
\ll \left(\frac{L_3}{C'}+\frac{L_5}D\right)
      \frac{T}{\sqrt{\log(2T)}}.
\]
Here \(O_r\gg\log(2r)\) and \(\sum_{r\le x}w(r)\ll\sqrt{\log(2x)}\). Splitting at \(\sqrt T\) gives \(\sum_{r\le T}rw(r)/O_r\ll T/\sqrt{\log(2T)}\). The last weight bound follows from the Euler-product majorant and prime Mertens in the class \(3\bmod4\). [Bennett–Martin–O’Bryant–Rechnitzer, Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5)

Consequently one may take \(T\) up to \(\min(C'/L_3,D/L_5)\). The period error is still on the \(1/\sqrt{\log(2T)}\) scale of the omitted-radical tail, while the retained groups include **all flags through physical moduli \(r^2\)**. The tail follows by summing \(w(r)(O_r^{-1}+D^{-1})\) over \(T<r\le H\) on the integer window, and \(w(r)/O_r\) on the periodic side. The earlier depth, initial-segment and distinct-shift errors apply separately. For instance, if \(\log(2H)=L\) and \(L_3,L_5\ll L^{1/4}\), one can take a sufficiently small constant times \(L^{3/4}\) as the radical cutoff and retain physical moduli up to order \(L^{3/2}\). The saving is in the admissible periods and the retained terms. The logarithmic exponent of the tail is unchanged.

## Native controls

- **One free axis.** With the deterministic 3-row at depth two and radical \(7\cdot71\), the core is \(210\times30\). The 7-lift is fixed on the 3-axis and free on the 5-axis. At \(H=706=3^4+5^4\), row \(4\bmod9\), the exact mean of the \(7^2\cdot71\) flag is \(1/14700\). The \(1/7\) fold agrees with literal enumeration for every legal 3-row.
- **Shared and free digits in the same group.** With outer primes \(7,43\), the \(42\times42\) core fixes both 7-digits and leaves the 43-lift free. All nine literal columns on the \(1806\times1806\) full orbit agree with the grouped calculation for every legal 3-row. At \(H=82\) and \(244\), the exact optima are \(8003617/11794083\) and \(40018106/58970415\), respectively. The invalid \(1/7\) fold gives the same \(5716868/8424345\) in both cases.
- **Finite joint square counts.** Take \(H=3^{29824}+5^{29824}\), \(c=4+210X,\ d=4+30Y\). All labels in the tested boxes are strictly below \(H\). The simultaneous square tests are \(4Y=0\bmod7\) and \(37X+67Y=0\bmod71\). The boxes \(1\times1,\ 77\times103,\ 81\times101\) give exactly \(1,17,18\) hits by both methods.

These are local survivor and divisibility results. They leave true normhood and witness existence at a prescribed target open.


### Replay

Run `python fold97.py`. These are normalized local survivor counts, not true representation frequencies.
