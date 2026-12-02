The archived H91 coupled-cover family fails **both** residue-mass hypotheses. Its base residues occupy a small coset, and even within the anchor chart its stride misses the entire \(6367^2\) lift class. The second obstruction persists after conditioning on the correct base residues.

### Archived family

Put \(p=199,\ q=6367,\ L=42333984\). The archived family uses
\[
(j,n)=(j_*,n_*)+(D_j u,D_n v),\qquad
D_j=13pqS,\quad D_n=qS,\quad S=157081129293072600000,
\]
with the literal anchors in the replay below. [Archived coupled-cover proof](https://github.com/Samsen879/a303656/pull/2616/files)

The exact gcds are
\[
\gcd(D_j,L)=\gcd(D_n,L)=22176,\qquad
\gcd(D_j,Lp)=p\cdot22176.
\]
Each axis occupies just \(1909=L/22176\) residues modulo \(L\). Thus **any** selection from this family has base total variation at least \(1-22176^{-2}\) from uniform. The intercept digit modulo \(p\) is also fixed once \(j\bmod L\) is given.

Within the anchor chart \(j=j_*,\ n=n_*+Lt\), the uniform interval model assigns mass \(1/(pq)\) to \(v_q(Q)\ge2\). The exact lift requires
\[
t\equiv463272\pmod{pq},\qquad 463272\equiv4848\pmod q.
\]
The archived progression, restricted to this chart, instead has \(t\in(D_n/22176)\mathbb Z_{\ge0}\), hence \(q\mid t\). Its mass on that lift class is **zero**. In fact \(p\nmid v\) gives \(v_p(Q)=1\), while \(p\mid v\) freezes the \(q^2\) read at \(2015q\) and gives \(v_q(Q)=1\). This explains the archive’s complete veto without an equidistribution assumption.

### Finite bound for strided intercepts

In a doubly eligible chart, take \(b=b_0+L(k_0+di)\) for \(0\le i<J\), and an interval of \(T\) consecutive \(t\)'s. Let \(\eta\) be the exact fraction of intercepts hitting the coincident digit \(k_*\). Solve \(di\equiv k_*-k_0\bmod p\). If \(\gcd(d,p)\) divides the right-hand side, count one class modulo \(p/\gcd(d,p)\). Otherwise \(\eta=0\).

The previous discrepancy bound now applies with an **exact signed intercept term**. The veto fraction differs from the uniform-digit chart benchmark by
\[
w\,\frac{q}{(p+1)(q+1)}(\eta-1/p)+E,
\]
where \(w\) is the survival factor from the other gates and \(E\) is the finite-\(t\) error. In particular, a stride divisible by \(p\) pins \(\eta\) to zero or one. For a raw intercept stride \(D\) that moves the base residue, split first by \(b\bmod L\). Within each base residue the digit stride is \(D/\gcd(D,L)\), so the same test applies.

On a chart with only \(p,q\) active, the finite error sharpens to
\[
|E|\le(1-\eta)\left(\frac2T+\frac1{p^2}\right)
+\eta\left(\frac3T+\frac1{p^2q}+\frac1{pq^2}\right).
\]
For distinct digits the upper survival set is one class modulo \(p\), with one possible tail class modulo \(p^2\). For coincident digits the upper set is one class modulo \(pq\), with possible tail classes modulo \(p^2q\) and \(pq^2\). Each class costs at most one count of interval discrepancy.

For the native slope-one chart based at \((3,178)\), use the nonunit digit stride \(d=p^2q\). On \(0\le t<10000\), **every** intercept with \(k_0=0\) has exactly **50** survivors, while **every** intercept with \(k_0=26\) has **zero**. The stride freezes the required reads modulo \(p^3\) and \(q^2\), so this holds for every \(J\).

The replay passed. The obstruction is specific to the archived residue restrictions. Transferring the bound to a different physical selection would require checking that selection’s base masses and within-chart lift classes.

Replay with `python3 -B verify.py`. Dependencies: [#2895](https://github.com/Samsen879/a303656/pull/2895) and [#2898](https://github.com/Samsen879/a303656/pull/2898).
