# Unconditional dyadic tail for close-pair Pell primes

For \(p\in[H^2,2H^2)\) with actual Pell order \(H<T_p\le2H\), I proved an \(O_E(H/\log H)\) bound on the distinct odd-valuation hits contributed by primes that have two native hits within \(\lfloor\sqrt H\rfloor\) of each other. The bound is uniform in the window offset. I also found a fixed-field and orbit obstruction that forces some native primes to have only one address per period. A genuine prime in the same dyadic regime shows why the close-pair bound does not control the full first-hit tail.

### A common-prime bound from the fixed quartic

Use the frozen \(R,M,\beta\), with \(E=\beta^{2M}\), \(x_k=\beta^{2R}E^k=u_k+z_k\sqrt{250}\), and \(y_k=x_k^2\). Put
\[
w_k=y_k+y_k^{-1},\qquad
Q(w)=w^2+356w+49284,\qquad Q(w_k)=10000W(z_k).
\]
The squared orbit has order \(t_p=T_p/\gcd(T_p,2)\). [Frozen Pell evaluator](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window)

Suppose \(p\mid W(z_k),W(z_{k+d})\), with \(0<d<t_p\), and set \(q_d=E^{2d}+E^{-2d}\). The oriented quotient \(y_{k+d}/y_k=E^{2d}\) gives two cases.

- **Different trace branches.** The traces of \(y_{k+d}/y_k\) and \(y_{k+d}y_k\) sum to \(w_kw_{k+d}=49284\). Their product is \(w_k^2+w_{k+d}^2-4=28164\). Hence
  \[
  p\mid J_{\rm cross}(q_d),\qquad J_{\rm cross}(q)=q^2-49284q+28164.
  \]
- **Same trace branch.** Since \(d<t_p\), the two \(y\)'s are distinct, so they are inverse to one another. Then \(q_d\equiv w_k^2-2\bmod p\). Eliminating \(w_k\) with \(Q\) gives
  \[
  p\mid J_{\rm same}(q_d),\qquad J_{\rm same}(q)=q^2-28164q+2428856324.
  \]

Both integer evaluations are positive and at most \(q_d^2\le4E^{4d}\) for \(d\ge1\), since already \(E^2>10^6\). Consequently all primes admitting such a pair at any offset, with \(1\le d\le D\), divide a single positive integer whose log is at most
\[
4D(D+1)\log E+2D\log4.
\]

For \(H\ge4\) and \(D=\lfloor\sqrt H\rfloor\), every prime in the stated order band has \(D<t_p\). In any window of length \(H\), each such prime has at most eight hit addresses, since \(T_p>H\). Thus the number of distinct odd-valuation hits from primes admitting a close pair is at most
\[
\boxed{\displaystyle
\frac{8\bigl(4D(D+1)\log E+2D\log4\bigr)}{2\log H}.}
\]
This counts all their odd-valuation hits, including hits outside the witnessing pair. The pair certificate itself only requires divisibility. The bound applies equally to new hits after any earlier exclusions.

### An actual singleton obstruction at \(p\asymp H^2\)

Write \(n_p=\operatorname{ord}_p(\beta^4)\). The inverse of any element of the squared orbit coset belongs to that coset exactly when
\[
\gcd(n_p,M)\mid 2R.
\]
Indeed, the coset is \((\beta^4)^R\langle(\beta^4)^M\rangle\), and the condition is precisely membership of \((\beta^4)^{-2R}\) in its step subgroup. If the condition fails, each trace branch has at most one address per \(t_p\)-period.

There is a separate obstruction to hitting **both** trace branches. For a native point, \(w-2=(x-x^{-1})^2=1000z^2\), so its quadratic character is \((10/p)\) away from zero. If both branches occur, the product of their \(w-2\) values is \(Q(2)=50000=10000\cdot5\). Thus \((5/p)=1\) is necessary, outside \(p=2,5\).

These tests combine on an explicit family. The frozen constants satisfy \(13\mid M\) and \(2R\equiv4\bmod13\). Therefore any prime with \(13\mid n_p\) and \((5/p)=-1\) has **at most one native address per squared period**. At \(p=6163\), I verified
\[
n_p=1027=13\cdot79,\quad T_p=t_p=79,\quad S_p=\{8\}.
\]
The sole address has \(v_p(W(z_8))=1\). Taking \(H=64\) gives \(H^2\le6163<2H^2\) and \(H<79\le2H\). The prime contributes a genuine odd hit in \([0,64)\), and there is no second native address in its period to supply a pair certificate. At \(k=453547=8+5741\cdot79\), the same address has valuation two.

### Exact replay

With the frozen `verify.py`, this checks the singleton and both oriented gap identities. The gap controls use \(p=839\) for the same branch and \(p=25799\) for different branches. Both pairs have original valuation one at both indices.


Run `python -I -B close_pair.py`. Root reproduced native same/cross-branch valuations and the literal singleton at p=6163. The theorem controls only the close-pair subclass, not the full critical band.
