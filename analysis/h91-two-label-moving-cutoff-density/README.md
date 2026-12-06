The two-label H91 density transfers to **ordinary integer intervals with a growing prime cutoff**. For the same fixed class of ordinary inert rows, the proportion passing every row \(r\le R(N)\) in a window of \(N\) consecutive anchor indices converges to the positive Haar value if
\[
R(N)\longrightarrow\infty,\qquad
R(N)=o\!\left(\frac{N\log^2 N}{\log\log N}\right).
\]
The convergence is uniform in the window’s starting index. There is also a native rounding obstruction. On the same frozen anchor, two long-period rows remove two points from one six-point window and none from the next.

### Moving-tail bound

Fix the anchor \(t=b+Bj\) and the finite list of triples \((m,g,\chi)\) from the two-label theorem. An eligible row has
\[
d_r=gD_r,\qquad D_r=\ell_1^{k_1}\ell_2^{k_2},\qquad r-\chi=mgD_r.
\]
Here \(g\mid B\), the distinct split labels \(\ell_i\) are coprime to \(B\), and the inert row has ordinary lift depth one. Let \(A(X)\) count eligible rows \(r\le X\). The degree-eight phase equation gives at most eight hit classes in \(j\bmod D_r\). If their total relative measure is \(\alpha_r\), then for **every** interval \(I\) of \(N\) anchor indices,
\[
\frac{\#\{j\in I:\text{some }Y<r\le R\text{ has odd valuation}\}}{N}
\le \sum_{r>Y}\alpha_r+\frac{8A(R)}{N}. \tag{1}
\]
Each class contributes at most \(N/D_r+1\) points. This charges the rounding term without any assumption about which rows collide on the same integer.

The new input is the size of that rounding budget.

| Row class | Bound for \(A(X)\) | Sufficient moving cutoff |
|---|---:|---:|
| All two-label rows | \(O(X(1+\log\log X)/\log^2X)\) | \(o(N\log^2N/\log\log N)\) |
| Both exponents one, label ratio bounded by fixed \(K\) | \(O_K(X/\log^3X)\) | \(o(N\log^3N)\) |
| Exactly one exponent one | \(O(X/\log^2X)\) | \(o(N\log^2N)\) |
| Both exponents at least two | \(O(\sqrt X(1+\log\log X)/\log X)\) | \(o(N^2\log^2N/(\log\log N)^2)\) |

For the count, fix \(c=mg\) and put \(Z=(X+1)/c\). The labels have product at most \(Z\). The uniform sieve from the previous proof counts prime \(u\le V\) with \(cAu+\chi\) prime in \(O_c(V/\log^2(2V))\), for any fixed prime power \(A\). Uniformity holds because changing \(A\) changes the local root counts at at most one extra prime. In the squarefree case, fix the smaller label \(x\le\sqrt Z\), apply the sieve up to \(Z/x\), and sum \(1/x\) over primes. Under the ratio bound both labels are at most \(\sqrt{KZ}\), so Chebyshev’s bound on the first label saves another logarithm. In the mixed case, the reciprocal sum over the nonsimple powers converges. Powers \(A>\sqrt Z\) can be counted trivially at cost \(Z\sum_{A>\sqrt Z}1/A=O(Z^{3/4})\). When both exponents are at least two, there are \(O(\sqrt V/\log V)\) prime powers of exponent at least two up to \(V\). Apply this to the larger power and sum \(A^{-1/2}\) over the smaller powers. Squares contribute \(O(1+\log\log Z)\), and higher powers contribute a bounded sum. [Bordignon–Lee, Selberg upper sieve, Theorem 2.1](https://arxiv.org/pdf/2211.11012#page=4)

Since \(D_r=(r-\chi)/(mg)\), dyadic summation of the row count gives
\[
\sum_{r>Y}\alpha_r\ll\frac{1+\log\log Y}{\log Y}.
\]
For a quantitative comparison to the Haar value \(\rho\), take \(Y=\min(R,\log N)\). At every \(r\le Y\), truncate the valuation at \(K_r=1+\lceil 2\log Y/\log r\rceil\). The exceptional read \(v_r\ge K_r\) has relative measure at most \(Y^{-2}\). All truncated reads have common period at most \((2Y^4)^{A(Y)}=N^{o(1)}\) in \(j\). Counting complete periods and the last partial period, and then using (1), yields
\[
\left|\frac{\#\{j\in I:\text{all class rows }r\le R\text{ are even}\}}{N}-\rho\right|
\ll
\frac{1+\log\log Y}{\log Y}+\frac{A(R)}N+N^{-1/2}.
\]
The theorem also gives an ordinary natural density for a fixed subset of the integers defined by checking each \(j\) only up to its own cutoff \(R(j)\). If \(R(j)\to\infty\) and \(R(j)=o(j\log^2j/\log\log j)\), every fixed prefix eventually applies, and (1) controls the remaining rows up to \(\max_{j<N}R(j)\).

### Exact rounding control

On \(b=399680053537090,\ B=2136761495307287\), the rows \(66587\) and \(90227\) have respective hit classes \(\{1900\}\bmod2561\) and \(\{44661,11745\}\bmod45113\). The six-point window starting at \(462875\) has two exact valuation-one hits, at its first and last points. The next six-point window has none. The prorated number of hits in either window is \(6(1/2561+2/45113)<1\). Both windows repeat after \(3523473642235781\) anchor steps with their full prime-square readings.


Run `python3 -I -B check.py` for the independent literal rounding replay. The ordinary integer density proved here is for the specified moving cutoffs, not the untruncated infinite intersection. The exact review anchor has the 161263 negative read, so no tenth is found.
