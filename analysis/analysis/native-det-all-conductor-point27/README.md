# Remove the prime-power restriction in native mixed packet conductors

The signed mixed-packet estimate extends to **every eligible reduced determinant conductor \(f\le X^{.27-\eta}\)** for fixed \(\eta>0\). No restriction on the prime-power part of \(f\) is needed. The gain comes from summing that part’s loss over conductors and holding the smaller packet prime \(p\) fixed in Cauchy–Schwarz. The original packet bands, endpoint weight, and coprimality conditions are retained.

### Phase audit and correlation loss

Write \(D=pq\), \(a=fg\), \(j_0=[e,d]\), and use the actual progressions
\[
g=g_*+Mj_0x,\qquad b=b_*+Mey.
\]
Fix a simultaneous lattice point \((U,V)\). Then \(B=e\Delta-U/j_0\), \(G=V/e\), and \(k_0\equiv-\Delta\bar D\bmod f\). The \(f\)-part of the low phase \(e(k_0v_*/(fM))\) cancels the constant from the determinant inverse phase. Its \(M\)-part is fixed after splitting \(\Delta\bmod M\).

The linear coefficient at modulus \(f\) is
\[
B\overline{DMe}=\overline{DM}\Delta-\overline{DM}U\,\overline{ej_0}.
\]
At \(\ell=p,q\), the corresponding coefficient is \(c_\ell\Delta-c_\ell U\overline{ej_0}\), where \(c_\ell=\overline{fM(D/\ell)}\). The \(g\)-translation contributes a phase independent of \(\Delta\) at fixed \(V\). The \(b\)-translation remains in the local phase as the shift \(b_*\) in \(x-J/x-b_*\). These formulas hold for nontrivial \(e,j_0\).

Write \(f=f_1s_2\), where \(f_1\) contains the primes occurring to exponent one and \(s_2\) contains the full prime powers of exponent at least two. Use Cauchy–Schwarz in the displacement classes modulo \(p\), the **smaller** packet prime. After the fixed \(M\)-split, the shifts in the correlation of the other factors are \(Mph\), where \(0<|h|\ll T/p<q\) and \(T=X^\delta fD/R\). Thus the shift is nonzero at \(q\). At a prime of \(f_1\) dividing \(h\), use the trivial complete correlation bound \(O(\ell)\). At every other prime of \(f_1\), use the \(O(\sqrt\ell)\) twisted correlation from the curve \(x-J/x-y+J/y=\mathrm{constant}\). The bound at \(s_2\) is trivial after Kloosterman normalization. CRT therefore gives
\[
O_\epsilon\!\left(X^\epsilon\sqrt{fq s_2}\sqrt{(f_1,h)}\right).
\]
The bad shifts are accounted for by \(\sum_{h\le H}\sqrt{(f_1,h)}\ll H\tau(f_1)\). The zero shift is the diagonal. Both packet mean subtractions can be zero-extended on the forbidden residues, so the correlation estimate does not restore a removed packet gate. [Bombieri’s additive curve bound](https://www.mathnet.ru/eng/mat462).

Completion modulo \(fq\) is valid on every displacement subinterval, since \(T/(fq)\ll X^\delta p/R\). The resulting normalized signed bound, divided by \(T\), is
\[
\ll_\epsilon X^\epsilon
\left(\sqrt{p/T}+\sqrt{\sqrt{fq s_2}/T}\right).
\]
At fixed \(U,V\), the hard dual cuts are intervals in \(\Delta\), because \(B\) is affine in \(\Delta\). The endpoint transform has adequate variation there. Differentiating its argument \(-\Delta/(fMD)\) costs \(O(R/(fD))\) up to logarithms, and differentiating the \(B\)-phase costs the same scale using the actual \(b\)-progression length. Partial summation on a strip of radius \(T\) therefore costs \(X^{O(\delta)}(\log X)^{O(1)}\) relative to the previous transform bound. This is absorbed by choosing \(\delta\) small. The physical endpoint weight is unchanged.

### Summing the prime-power loss

Before cancellation, the per-\((f,p,q)\) lattice area budget, up to the small coprimality multipliers and \(X^\epsilon\), is \(f^{3/2}\sqrt{pq}/R\). Multiplying by the two signed savings above gives respectively
\[
\frac{f\sqrt p}{\sqrt R},
\qquad
\frac{f^{5/4}q^{1/4}s_2^{1/4}}{\sqrt R}.
\]
Keep these separate when summing the native bands. Their packet factors cost \(X^{.460}\) and \(X^{.3925}\), respectively.

The apparent \(s_2^{1/4}\) loss is summable. A possible \(s_2\) is powerful and divides \(f\), so
\[
\sum_{f\le F}s_2(f)^{1/4}
 \le F\sum_{s\ {\rm powerful}}s^{-3/4}\ll F.
\]
The series converges by writing \(s=u^2v^3\) with \(v\) squarefree. Thus the full signed area contribution for \(f\le F\) in the high-conductor sector is
\[
O_\epsilon\!\left(X^\epsilon E^3
  \left[X^{.460}F^2+X^{.3925}F^{9/4}\right]\right).
\]
At \(F=X^{.27-\eta}\), \(E=X^{\eta/4}\), both terms are power-smaller than \(X\). The constant lattice-count term is smaller, and the packet principal averages were already paid in this range. The large-multiplier remainder stays \(O_\epsilon(YX^\epsilon/E)\) by the full Ramanujan recombination, including large \(d\mid J\). The high-conductor argument applies from \(X^{.255}\), overlapping the prior all-conductor bound. The two \(g=0\bmod\ell\) exclusion terms vanish after full inversion on this high sector, since \(0<g<p,q\). Both shifted inverse unit exclusions remain.


### Replay

Run `python3 -I -B replay.py`. Builds on #1999/#2002/#2005. Candidate full signed mixed-packet bound for every eligible f <= X^(.27-eta), via smaller-p conditioning and summability of the powerful part. Root exact nontrivial e,j0 phase and zero-shift control replayed. Independent analytic audit pending; no Boolean lower bound and no unrestricted high conductor bound.
