# Simultaneous first-four Gram trace veto and exact finite-CRT criterion

**The same frozen progression now excludes the first four Gram traces simultaneously.** For every \(k\equiv18\pmod{75\,688\,829}\), the following are exact valuation-one certificates at the same integer \(Z\).

| \(j\) | Gram term \(N_j\) | Inert prime \(p\) | \(N_j\bmod p^2\) |
|---:|---|---:|---:|
| 1 | \(6Z^2+1\) | 83 | \(83\cdot57\) |
| 2 | \(16Z^2+5\) | 17923 | \(17923\cdot14280\) |
| 3 | \(26Z^2+11\) | 11 | \(11\) |
| 4 | \(36Z^2+19\) | 19 | \(19\) |

The new \(j=3,4\) certificates hold on **every** original frozen index. The original protection gives \(11\mid Z\) and \(19\mid Z\), so the two linear-in-\(Z^2\) terms have the displayed residues without imposing any new phase. I reran the #213 verifier and confirmed the nine positive identities and all 47 negative blocks. The replay below also checks \(2t+73\equiv4259\cdot4017\bmod4259^2\). [Frozen Pell-250 progression #213](https://github.com/Samsen879/a303656/pull/213)

If \(t+25\) has an integer two-square representation on the joint progression, its least primitive square-direction height satisfies
\[
\boxed{H\le10Z^2+11-\left\lceil\sqrt{92Z^2+58}\right\rceil}.
\]
The existence of that representation remains open.

### Uniform CRT criterion and its limit

Write \(m=R+Mk\), \(Y+Z\sqrt{250}=\beta^{2m}\), and \(N_j=(10j-4)Z^2+j^2+j-1\). For an inert prime \(p\) and an odd positive integer \(e\), take
\[
T=\operatorname{ord}_{p^{e+1}}(\beta^{4M}).
\]
The exact condition \(v_p(N_j)=e\) is a union of index classes mod \(T\). Indeed, \(1+500Z^2=\operatorname{Re}(\beta^{4m})\), and 500 is invertible at every inert prime. Each class \((r,T)\) can therefore be certified by evaluating \(N_j(r)\bmod p^{e+1}\).

For any chosen finite prime and depth list, make one vertex per certified class, grouped by \(j\). Two vertices from different groups are compatible exactly when
\[
r_i\equiv r_\ell\pmod{\gcd(T_i,T_\ell)}.
\]
**A clique choosing one vertex from every group is necessary and sufficient** for a joint certificate using that list. Generalized CRT gives a single class modulo the lcm of the chosen periods. The native conflict at 83 is a strict negative control. The \(j=1\) addresses are \(16,18\bmod41\), while the \(j=2\) addresses are \(36,39\bmod41\). Both terms admit valuation one separately at 83, but the two groups have no compatible pair at that prime.

The protected primes themselves certify a periodic set of trace indices on the entire frozen orbit. For \(p=3,7,11,19,23,31\), the orbit has \(p\mid Z\), so \(N_j\equiv j^2+j-1\bmod p^2\). Only \(11,19,31\) have roots. For each of those primes the two roots mod \(p\) each have one lift mod \(p^2\), so the union of the three valuation-one certificates has exact density \(12402116/41977441\) **in \(j\)**, uniformly in \(k\).

There is also a finite-panel limitation for arbitrary \(J\). Given any fixed finite set of inert primes, choose \(j\equiv2/5\bmod p\) for each \(p\ne11\) in the set and \(j\equiv0\bmod11\) if 11 is present. CRT supplies infinitely many positive \(j\) in one class. At the former primes the \(Z^2\) coefficient vanishes and \(N_j\equiv-11/25\ne0\bmod p\). At 11, the frozen \(11\mid Z\) gives \(N_j\equiv-1\bmod11\). Thus the entire panel misses these \(j\) at **every** frozen \(k\), regardless of the depths checked. A panel can still certify a prescribed finite \(J\), as the first four traces demonstrate.

### Height calculation

Let \(S=10Z^2+1\), \(W=100Z^4+36Z^2+5\), and \(h_*\) be the minimum of the four reflection heights from the reduced Gram matrix. If \(h_*\) exceeds the claimed bound, then \(h_*>10Z^2+11-10Z\), since \(\lceil\sqrt{92Z^2+58}\rceil\le10Z\) for \(Z\ge8\). In this range \(W<3h_*^2/2\), as follows from \(10Z^2-10Z\ge(35/4)Z^2\). This forces odd Gram diagonals by the four-vector parity argument. [Four-vector height rule #1419](https://github.com/Samsen879/a303656/pull/1419/files)

Write the half-sum and half-difference of the diagonals as \(U,V\), and the off-diagonal as \(C\). Then \(W=U^2-V^2-C^2\), with \(U=S+2j\) and \(V,C\) even. The identity \(N_j=(V/2)^2+(C/2)^2\) and the joint veto give \(j\ge5\). Put \(U_0=S+10\). The four heights give \(V,|C|\le U-h_*\), and Gauss reduction gives \(U<2h_*\). Hence \(u^2-2(u-h_*)^2\) increases on \([h_*,U]\). Evaluating first at \(h_*\) gives \(h_*^2\le W<U_0^2\), and evaluating at \(U_0\le U\) gives \(W\ge U_0^2-2(U_0-h_*)^2\). Since \((U_0^2-W)/2=92Z^2+58\), this contradicts the assumed height.

### Standalone replay


The original +25 witness is unresolved. Exact joint class and uniform protected-index obstructions are controls, not an integer existence statement.
