**Iterating the forced rejection raises the almost-all modulus bound to \((\log X)^{5/3-o(1)}\).** The iteration exposes a full rejecting row, then chooses a new earlier shift that passes every exposed row. This forces the next rejection to use a distinct prime. The count stops when the product of the exposed prime-power factors is large enough to charge against the certificate modulus.

Let \(\mathcal H=\{3^c+5^d:c,d\ge0\}\) consist of distinct shifts, and let \(M_*(H)\) be the least modulus of a residue class whose local two-square tests admit \(H\) and reject every lower shift. Put \(L=\log X\) and \(\ell=\log L\). For some absolute \(C>0\), all but a vanishing fraction of the shifts \(H\le X\) satisfy
\[
\boxed{\displaystyle M_*(H)>L^{5/3}\exp\!\left(-C\frac{\ell}{\log\ell}\right).}
\]
This includes arbitrary prime-power depths and an arbitrary dyadic part.

## Compression after exposing more rows

Fix a cutoff \(Z\). Keep all rows at primes at most \(Z\), and expose additional rows of total physical modulus \(R\), supported on odd inert primes above \(Z\). If the combined class admits any label, it admits an actual label at most
\[
\exp(C_Z R),\qquad \log C_Z=O(Z^2).
\]

The useful point is that the exposed rows’ Euler period can be **reused** in the small-prime compression. Let \(P\) be the small-prime support and set
\[
D_0=\operatorname{lcm}(2,\{p-1:p\in P,\ p\ne2\}),\quad
D=\operatorname{lcm}(D_0,\varphi(R)),\quad
s_p^0=v_p(5^{D_0}-1).
\]
Then \(s_p=v_p(5^D-1)=s_p^0+v_p(D/D_0)\). Put \(J=\prod_{p\in P}p^{s_p}\) and
\[
K=\prod_{\substack{p\in P\\p\ne3}}(p-1)p^{s_p^0-1}.
\]
The Euler period of the prime-to-3 part of \(J\) divides \(KD\), since its extra factor is \(\prod_{p\ne3}p^{v_p(D/D_0)}\). Also \(\varphi(R)\mid D\). Thus the 3-exponent can be reduced to below \(s_3+KD\), preserving its residues modulo \(JR\), with \(s_3=0\) if 3 is absent.

Reduce the 5-exponent modulo \(D\), then vary it by \(Dt\). This preserves the exposed residues modulo \(R\). At each small prime the next two digits can be chosen as \(t\bmod p^2\) varies. At an inert prime, a decided even valuation is already stable, and a zero prefix can be repaired at the first available even valuation. At 2, a residual one bit short of deciding the odd part needs one repair bit, and a zero prefix can be lifted to odd part \(1\bmod4\) using two bits. CRT gives a 5-exponent below \(D\prod_{p\in P}p^2\).

Both exponent bounds are \(O_Z(R)\) because \(D\le D_0\varphi(R)\). Finally, \(\log D_0=O(Z\log Z)\) and \(s_p^0\log p\le (p-1)\log5+v_p(D_0)\log p\) at odd primes. These bounds give \(\log C_Z=O(Z^2)\), uniformly over the small support and its row depths.

## Adaptive counting

An optimum modulus has form \(M=2^a m^2\), with \(m\) inert-supported. Split odd primes impose no local constraint, and odd inert depths pull back from the preceding even depth.

Fix \(0<\xi<1\) and choose \(Z\) so that
\[
S_Z(\xi)=\sum_{p>Z}\sum_{j\ge1}p^{-1-(1-\xi)j}<\tfrac12.
\]
For a lower endpoint cutoff \(X_0\), put \(Q=(\log X_0/(2C_Z))^{1/2}\). Consider a residue class whose first admitted label is \(H\ge X_0\).

Start by exposing all rows at primes \(\le Z\). While the exposed large-prime product in the root \(m\) is below \(Q\), the compression lemma supplies an earlier admitted label. Choose the **first** admitted label of the exposed class, so the choice depends only on the rows already seen. Some unexposed prime must reject it. Expose that prime’s full row and continue. The process must reach an ordered list of distinct primes \(p_1,\ldots,p_k\) whose marked divisor
\[
V=\prod_{i=1}^k p_i^{j_i}\ge Q,\qquad j_i=v_{p_i}(m).
\]

For a **fixed ordered list** and a uniform class modulo \(M\), conditional on the rows already exposed, the new row at \(p_i\) is uniform. Rejecting the selected earlier label requires its prescribed residue modulo \(p_i\), so the conditional probability is at most \(1/p_i\). The list therefore costs at most \(\prod_i p_i^{-1}\) in class density. This argument allows the earlier label to change with the exposed residues, and it does not condition the probability estimate on a successful completion.

Write \(Y=(B/2^a)^{1/2}\). For any ordered marked list, \(V\mid m\), so there are at most \(Y/V\) eligible roots \(m\le Y\), each contributing at most \(2^aY^2\) classes before the rejection conditions. Summing over lists and dropping distinctness for the upper bound costs
\[
\sum_{\substack{\text{ordered marked lists}\\ V\ge Q}}
 \frac1V\prod_i\frac1{p_i}
\le Q^{-\xi}\sum_{k\ge1}S_Z(\xi)^k
\le Q^{-\xi}.
\]
Summing \(2^aY^3=B^{3/2}2^{-a/2}\) over \(a\) gives the general estimate
\[
\boxed{\displaystyle
\#\{H\ge X_0:M_*(H)\le B\}\ll B^{3/2}Q^{-\xi}.}
\]
Each counted class supplies at most one first shift.

For the explicit \(o(1)\) in the exponent, take \(X_0=\exp(L/\ell)\), \(Z=\lfloor\ell^{1/4}\rfloor\), and \(1-\xi=d/\log\ell\) with a sufficiently large absolute \(d\). The elementary Chebyshev bound, applied on dyadic intervals, gives
\[
S_Z(\xi)\ll
 \frac{Z^{-(1-\xi)}}{(1-\xi)\log Z}<\tfrac12.
\]
Here \(p^{-(1-\xi)}\le Z^{-(1-\xi)}\) also bounds the geometric-series denominator away from zero. The compression estimate gives \(\log Q\ge \ell/2-O(\sqrt\ell+\log\ell)\). Thus the count is \(o(L^2)\) for \(B=L^{5/3}\exp(-C\ell/\log\ell)\) with sufficiently large \(C\). The labels below \(X_0\) contribute \(O(L^2/\ell^2)\). There are \(\Theta(L^2)\) distinct labels through \(X\), as seen for the lower bound by placing the 3-powers between \(X^{1/4}\) and \(X^{1/2}\) and the 5-powers below \(X^{1/8}\), giving disjoint intervals across 3-powers.

## Native dependence controls

Freeze \(n\equiv128\bmod144\). The first admitted shifts are \(6,28,126,128\).

- Among the ten rows modulo \(121\) that reject 6, the row \(28\bmod121\) leaves 28 as the next label, while the other nine leave 126. So the next marked label genuinely depends on the exposed row.
- The same 11-row rejects **both** fixed labels \(6,28\) with probability \(9/121\). A bound of \(1/121\) obtained by charging that prime twice would fail. In contrast, exposing a fresh 19-row after the 11-row gives the literal joint probability \(180/43681<1/(11\cdot19)\).
- Both adapted branches have real first-shift targets. The replay checks \(7528020388400=126+1820215^2+2053007^2\) and \(13833696499904=128+2660424^2+2599200^2\), including every lower shift. It also checks an actual stopped path at \(H=32\) with marked root products \(19,209\) crossing a budget of 200.

This is a lower bound on the **least certificate modulus**. It gives neither a comparable lower bound on the first witness height nor an obstruction to representing a prescribed integer. See [OEIS A303656](https://oeis.org/A303656) for the original conjecture.



## Replay

Run `python expose103.py`. The replay checks the finite controls; the asymptotic estimate is proved above.
