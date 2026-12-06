# Exact four-bit CRT sign intersection

### Certificate and proof

Fix the assigned trace roots and the original cap \(p^k\). Write \(H,x,y\) for the oriented Pell and spectral units, with \(H\) of order \(N\), \(x=H^a\), \(y=H^b\), and \(p\nmid N\). These are the native torsion relations through the cap. In either literal block \(N=9d\), \(x=\alpha^m\), \(y=\beta^{11}\), and the cube orientation gives \(a,b\equiv1\bmod3\). The ninth cell retains the specified value of \(a+b\bmod9\).

Use bits \(1,2,4,8\) for \((++),(+-),(-+),(--)\). For the word \((u,v,c)\), sign \(\sigma=(\epsilon,\eta)\) gives
\[
L_\sigma=\epsilon ua+\eta vb-c,\qquad z_\sigma=H^{-c}x^{\epsilon u}y^{\eta v}.
\]
For a primary projection \(q=\ell^j\mid N\) and power \(h\), the order of \(z_\sigma^{hN/q}\) is
\[
\frac{q}{\gcd(q,hL_\sigma)}.
\]
This holds through \(p^k\). The kernel of reduction on units has no prime-to-\(p\) torsion, by expanding \((1+p^t w)^N\) modulo \(p^{t+1}\). Equivalently, for a declared order \(R\mid N\), the cyclotomic factor \(\Phi_R\) vanishes through the cap exactly when the reduction has order \(R\). In the factorization of \(X^N-1\), the other cyclotomic factors are units at that root.

For each \(\ell\), build a histogram \(F_\ell[t]\) of allowed cells \((a,b)\bmod\ell^{v_\ell(N)}\) whose **exact** surviving sign mask is \(t\). Evaluate every test at that \(\ell\) on the same cell, including tests at different depths. Initialize \(C[I]=1\) for the eligible mask \(I\), with the other counters zero. Update by
\[
C_{\rm new}[r]=\sum_{s\mathbin{\&}t=r} C[s]\,F_\ell[t].
\]
For a product of primary cell domains, CRT makes every pair of partial and new cells a unique extended address. Its mask is their intersection, proving the recurrence by induction. A supplied address has a certificate **iff its final mask is nonzero**. A family contains a certificate iff \(\sum_{r>0}C[r]>0\). A nonempty family is covered iff \(C[0]=0\). The fold uses 16 counters. A disjunction of coupled complete orders must retain the order alternative as well as the sign.

There is a separate version for mixed **physical** depths. Given a cap \(A\) and the assigned trace at each component, let \(D_{j,\sigma}\) be the unitary divisor containing whole primary powers that pass test \(j\) for sign \(\sigma\). The passing divisor is \(\operatorname{lcm}_\sigma\gcd_j D_{j,\sigma}\). One sign works over the entire cap iff one inner gcd equals \(A\). The replay checks this distinction at \(A=181^2\cdot271\), where the four supports are \(181^2,1,1,271\).

### Native control and inline replay

At \(p=67763063787851521\), the original signed \(V=D_{15gd}(38)-1\) has valuation one. The assigned reciprocal roots have reduced folds \((2365,473)\). With \(r=29\cdot137\cdot293\cdot1187\), the oriented addresses are \((6815261554,2489825329)\bmod 9r\), with ninth pair \((7,7)\). Require order one at the four stock projections and order three at the ninth projection. The two intercepts below give, respectively, four unit cyclotomic gcds and a unique gcd \(p\) for \((--)\), all checked modulo \(p^2\).



Run python3 -IB verify.py. The inline native example is a transfer on a smaller order and certified physical depth one, not a full-top prime. The DP theorem concerns the specified independent primary cell domains (or explicitly retained coupled order alternatives).
