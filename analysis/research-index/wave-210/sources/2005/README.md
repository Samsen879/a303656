# Cancel the doubly centered native packet sector for bounded prime-power part

I obtained signed cancellation in the doubly centered area term for conductors \(X^{.255}\le f\le X^{.261}\) whose prime-power part is at most \(X^{.03}\). Here the prime-power part is the product of the full powers \(\ell^j\parallel f\) with \(j\ge2\). In particular, the result covers **all squarefree conductors** in that interval. It extends the mixed signed-error bound beyond \(X^{.258}\) on this family, with the original endpoint weight, coprimality conditions and two packet bands.

### The determinant factor has the same local phase

Fix a compatible small-multiplier row with \(j_0=[e,d]\), and fix its lattice point \((U,V)\). Then \(G=V/e\), \(B=e\Delta-U/j_0\) and \(k_0\equiv-\Delta\bar D\bmod f\). Split \(\Delta\) into the fixed classes modulo \(M\).

At modulus \(f\), the \(f\)-part of \(e(k_0v_*/(fM))\) cancels the constant \(-k_0\overline M v_*\) from the reduced determinant phase. The remaining \(M\)-part is constant on each chosen class. The linear completion coefficient at \(f\) is
\[
B\overline{DMe}=\overline{DM}\Delta-\overline{DM}U\,\overline{ej_0}.
\]
Thus the actual determinant factor, including its direction translation, has the same shape as the packet factors. At each prime factor of \(fpq\) the local function, up to a constant phase, takes the form
\[
L_\ell(n)=\ell^{-1/2}\mathbf1_{n\ne0}
\sum_{x\bmod\ell}^{*}e_\ell\!\left(cn(x-J/x-b_*)+\beta x\right),
\qquad cJ\ne0\bmod\ell.
\]
At \(p,q\) use its mean-zero version. The prime-power factors of \(f\) can retain their exact phases and be bounded trivially after Kloosterman normalization. All three inverse unit domains stay in place.

### Uniform correlation and the signed saving

For every nonzero shift \(t\bmod\ell\) and every additive twist \(h\),
\[
\sum_{n\bmod\ell}L_\ell(n+t)\overline{L_\ell(n)}e_\ell(-hn)
\ll\sqrt\ell .
\]
Here is a direct check of the hypotheses behind this bound. Initially include the two omitted arguments \(n=0,-t\). Orthogonality gives a sum on the curve \(F(x)-F(y)=h/c\), where \(F(x)=x-J/x-b_*\), with phase \(tcF(x)+\beta(x-y)\). Restoring the two omissions costs \(O(\sqrt\ell)\) after normalization: at a nonzero argument the normalized Kloosterman sum is bounded, and only the argument zero can have size \(O(\sqrt\ell)\).

For \(h=0\) the curve is the union of \(x=y\) and \(xy=-J\). The two restrictions of the phase give ordinary Kloosterman sums. On the second component the linear and inverse coefficients cannot both vanish because \(t\ne0\) and \(\ell\) is odd. For \(h\ne0\), the discriminant as a quadratic in \(x\) is
\[
(y-J/y+h/c)^2+4J.
\]
Over the algebraic closure at least one of its two levels for \(y-J/y\) is a regular value. Otherwise translation by \(h/c\) would preserve the two distinct critical values, which is impossible in odd characteristic. The discriminant therefore has a simple zero, proving geometric irreducibility. On the branch \(y\to\infty,\ x=y+h/c+O(1/y)\), the additive phase has a simple pole with coefficient \(tc\). The smooth model has bounded genus and pole degrees, so the additive curve bound applies. Subtracting the local means changes the twisted correlation by \(O(\sqrt\ell)\), since each normalized mean is \(O(\ell^{-1/2})\). [Bombieri, *On exponential sums in finite fields*, Theorem 5](https://www.mathnet.ru/eng/mat462).

Write \(f=f_1f_2\), where \(f_2\) is the prime-power part. For fixed \(U,V\), the displacement interval has length at most \(T=X^\delta fD/R\). Apply Cauchy–Schwarz in residue classes modulo the larger packet prime \(q\), after the fixed split modulo \(M\). The \(q\)-kernel is constant on each class. Off-diagonal shifts have the form \(Mqh\) with \(0<|h|\ll T/q<p\). Complete the resulting correlations modulo \(fp\). CRT, the prime correlation bound, and the trivial bound at \(f_2\) give
\[
O_\epsilon\!\left(X^\epsilon\sqrt{fp f_2}\sqrt{(f_1,h)}\right)
\]
for each complete additive twist. Completion on the intersecting interval adds logarithmic factors. The gcd loss sums because \(\sum_{1\le h\le H}\sqrt{(f_1,h)}\ll H\tau(f_1)\). Consequently, uniformly on displacement subintervals, the normalized signed sum is
\[
\ll_\epsilon X^\epsilon T
\left(\sqrt{q/T}+
\sqrt{\sqrt{fp f_2}/T}\right).
\]

This estimate also handles the actual endpoint weight by partial summation. At fixed \(U,V\), the sharp strip and dual cuts intersect in an interval in \(\Delta\), since \(B=e\Delta-U/j_0\). Inside that interval the direction transform has total variation, relative to its previous size bound, at most \(X^{O(\delta)}(\log X)^{O(1)}\). Differentiating its endpoint factor uses \(\xi=-\Delta/(fMD)\), while differentiating its \(B\)-phase uses the actual \(b\)-progression length. Both derivatives have scale \(O(R/(fD))\) up to logarithms. The low \(M\)-phase was held fixed in the class split above.

On the stated bands, \(q/T\ll X^{-.025}\) and \(\sqrt{fp f_2}/T\ll X^{-.0275}\), up to constants and the arbitrarily small cutoff losses. This saves \(X^{-1/80+\epsilon}\) in the previous lattice budget, uniformly in the lattice point. The number of points in the union over \(\Delta\) is still \(O(1+T^2e^2j_0^2/D)\). With \(E=X^{.001}\), the area contribution is therefore
\[
O_\epsilon\!\left(X^{.355+2.5(.261)+3(.001)-1/80+\epsilon}\right)
=O_\epsilon(X^{.998+\epsilon}).
\]
The constant lattice-count term is smaller. The principal prime averages are already below main order throughout this interval. The two \(g=0\bmod\ell\) exclusion terms vanish after full inversion because \(0<g\ll X^{.245}<p,q\). The shifted denominator exclusions remain. For the large coprimality multipliers, the exact Ramanujan recombination still gives \(O_\epsilon(YX^{-.001+\epsilon})\), including large \(d\mid J\). Thus the bound concerns the original signed mixed packet error on this conductor family.


### Replay

Run `python3 -I -B replay.py`. Related #1999 and #2002. Candidate signed error bound on conductors X^.255 <= f <= X^.261 with prime-power part <= X^.03, including squarefree f. Exact finite determinant and correlation-to-curve reconstruction passed. Geometric/analytic estimates await independent audit; no Boolean lower bound or unrestricted high-f extension.
