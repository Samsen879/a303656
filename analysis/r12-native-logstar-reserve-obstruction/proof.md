**The required number of physical reserve primes tends to infinity along \(H=3^c+5^d\) as \(d\to\infty\), uniformly in \(c\).** This holds with both the \(2\)-adic and \(3\)-adic heads free or absent, with arbitrary row depths, and with no bound on the certificate modulus. Already the earlier shifts \(3^c+5^{d-j}\) force the result. In particular, one can take \(c=d\) so both endpoint exponents grow.

More quantitatively, write \(\log_5^* d=\min\{i:d\le E_i\}\), where \(E_0=1\) and \(E_{i+1}=5^{E_i}\). A certificate with at most \(K\) reserve primes must satisfy
\[
\log_5^* d\le 2K+4+\lceil\log_2(K+1)\rceil.
\]
This is a lower bound on the number of distinct reserve primes in a local certificate. It gives no bound on the height of a two-square witness.

### Joint head residual and the collision bound

A row at \(p\) specifies \(a_p\bmod p^{e_p}\) such that \(a_p-H\) is a sum of two squares modulo \(p^{e_p}\). It rejects \(h\) when \(a_p-h\) fails that local test. The reserve primes are \(p\ge7\) with \(p\equiv3\bmod4\). Such a row can reject only shifts in **one class modulo \(p\)**, because every unit modulo \(p^{e_p}\) is a sum of two squares. More generally, a nonzero residue at an inert prime passes exactly when its visible valuation is even. The unit assertion follows by writing any residue modulo \(p\) as a sum of two squares and lifting at a nonzero coordinate. At \(2\), an integer of valuation \(v\) passes at every depth when its odd part is \(1\bmod4\). An odd unit \(1\bmod8\) is a square at every finite depth, and for a unit \(5\bmod8\) one can subtract \(4\) first. Multiplying by \(2\) preserves the two-square property.

Fix any proposed certificate and a cutoff \(T\ge7\). Let \(O\) consist of \(3\) and the selected reserve primes at most \(T\). At each of these rows choose an integer representative of \(a_p-H\) with even valuation or equal to zero. At \(2\), choose a representative with odd part \(1\bmod4\) or equal to zero. These representatives always exist. In the dyadic case the odd part is forced to be \(1\bmod4\) when both unit bits are visible, and can be lifted to \(1\bmod4\) when only one is visible. An absent head can be included for this step using the zero representative. Write \(s_p\) for the chosen valuations, with \(s_p=\infty\) for zero.

Set
\[
h_j=3^c+5^{d-j},\qquad
\Delta_j=H-h_j=5^{d-j}(5^j-1).
\]
For \(p\in O\), put \(o_p=\operatorname{ord}_p(5)\), \(b_p=v_p(5^{o_p}-1)\), and \(P=\operatorname{lcm}_{p\in O}o_p\). Whenever \(P\mid j\), the binomial lifting identities give
\[
v_p(\Delta_j)=b_p+v_p(j)\quad(p\in O),\qquad
v_2(\Delta_j)=2+v_2(j).
\]
Choose \(\delta_p\in\{0,1,2,3\}\) so \(b_p+v_p(P)+\delta_p\) is even and differs from \(s_p\). Choose \(\delta_2\in\{0,3\}\) so \(2+v_2(P)+\delta_2\) is at distance at least two from \(s_2\), with either choice allowed when \(s_2=\infty\). Both choices exist.

Take \(B=P2^{\delta_2}\prod_{p\in O}p^{\delta_p}\) and write \(j=Bu\). Impose \(u\equiv1\bmod p\) for \(p\in O\). If \(k=v_2(B)\), the odd part of \(\Delta_j\), for odd \(u\), is congruent modulo \(4\) to
\[
\frac{5^{2^k}-1}{2^{k+2}}\frac{B}{2^k}\,u .
\]
Indeed \(v_2(5^{2^k}-1)=k+2\) by repeated squaring, and the binomial expansion of the remaining odd power gives the displayed unit. Thus one odd class of \(u\bmod4\) makes that unit \(1\bmod4\).

CRT now gives a progression \(j=j_0+tQ\) with
\[
1\le j_0\le Q,\qquad Q=4B\prod_{p\in O}p\le 32T^{5(K+1)}.
\]
**Every point of this progression with \(j\le d\) survives all the small rows together.** At an odd small prime, the representative of \(a_p-H\) and \(\Delta_j\) have distinct even valuations, or the representative is zero. At \(2\), the valuations differ by at least two when both terms are nonzero, so adding them preserves the smaller term’s odd part modulo \(4\).

To finish, let \(u_*=K+1\), \(F(T)=32T^{5u_*}\), and define
\[
T_0=64u_*^2,\qquad T_{i+1}=5^{u_*F(T_i)}.
\]
Among the \(K+1\) disjoint intervals \((T_i,T_{i+1}]\), \(0\le i\le K\), at least one contains no selected reserve prime. Use its \(T_i\) in the small-row construction. If \(d\ge u_*F(T_K)\), the first \(K+1\) progression points are available. A remaining prime \(p>T_{i+1}\) can hit at most one of them. A collision between distinct indices \(j,j'\) would require
\[
p\mid 5^{|j-j'|}-1,\qquad 0<|j-j'|\le K F(T_i),
\]
but the positive integer on the right is smaller than \(p\). Thus at most \(K\) points are rejected, leaving an earlier shift uncovered.

For the stated rate, \(u_*F(T)\le5^T\) for \(T\ge64u_*^2\), by taking base-five logs and using \(\log_5 T\le\sqrt T\). Each threshold step therefore costs at most two tower levels. Also \(64u_*^2\le E_{3+\lceil\log_2u_*\rceil}\). This gives \(u_*F(T_K)\le E_{2K+4+\lceil\log_2u_*\rceil}\).

### Exact native replay

The replay constructs a common surviving progression for actual rows at \(2,3,7\). Rows at \(11,23\) each reject one of its four tested shifts. The countercontrol at \(19\) rejects **all four** at exact valuation one while preserving endpoint legality. This shows why a prime being above the small cutoff alone does not give the singleton bound.

Run `python replay.py` to reproduce the arithmetic controls.
