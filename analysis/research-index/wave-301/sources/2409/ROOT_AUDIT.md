I rederived Q4’s low-conductor bound from the inline report and obtained **one fewer logarithm**:
\[
\sum_q |E_{\le B}^{\,q}(T)|\ll B(\log(2X))^{18}.
\]
The bound is uniform in the finite cutoff \(T\), the original start, and each phase. I also verified the empty-block argument transferring negative variation to the double-high remainder. The constant \(2/27\) uses the inherited unweighted zero mode \((8/27+o(1))H\). The original Q4 archive remained unavailable, so this was an independent reconstruction from the inline equations.

There is a scoped bridge to the strip calculation. **A smooth frequency band at \(|\xi|\asymp X^{7/30}(\log\log X)^{3/4}\) can be removed from Q4’s double-high remainder at \(o(H/\log v)\) in \(q\)-block \(\ell^1\).** Q4’s negative-variation obstruction survives the removal.

### Conductor and endpoint audit

Write the determinant-\(24\) matrix with top row \(g(a,b)\), primitive norm \(q=2^eQ=a^2+b^2\), and bottom row \((c,b_1)\). Set \(r'=(ac+bb_1)/2^e\) and \(k_0=24/(g2^e)\). The reconstructed bottom entries are
\[
(c,b_1)=Q^{-1}(ar'-bk_0,\;br'+ak_0).
\]
The exact phase congruence is
\[
2^e(r'^2+k_0^2+g^2Q^2)\equiv(4\alpha+48)Q\pmod{864}.
\]
For \(e=0\), the nonempty classes have even \(g,k_0,r'\). For \(e=1\), the parity condition is \(r'+k_0\equiv g\bmod2\). Thus the phase gate is an even function of \(r'\) of period \(216\). The two divisibility branches follow from the squares \(r'^2+(k_0\pm gQ)^2\). In particular \(D_\tau=\gcd(k_0+gQ\tau,dQ)\) is coprime to \(Q\). A shared prime \(p^a\Vert Q\) with \(p\mid d\) retains its full \(p^{a+1}\) root modulus. A zero branch at an unshared \(p\mid d\) contributes a single residue.

My independent exact arithmetic checker compared the CRT output with literal reconstructed integer coordinates. Both phases passed the modulo-\(125\) lift at \((q,g,d)=(25,12,5)\), the modulo-\(2197\) lift at \((338,1,13)\), and the phase-live zero-branch control at \((26,1,5)\). The checker includes both signs of the half-endpoint correction. A lower endpoint \(Z\) contributes \(-1/2\) at equality and an upper endpoint \(Z+H\) contributes \(+1/2\).

For the low-conductor bound, pair the real phase and root sums before summing \(h=(n/c)\ell\). Möbius removal of \((\ell,c)=1\) and the uniform sine-harmonic bound cost \(O(2^{\omega(n)}\sigma(c)/n)\). The condition \(c\mid n\) gives
\[
\sum_{c\mid n,\,c\le B}\sigma(c)\le B\tau(n)\sigma_{-1}(n).
\]
The ordinary and shared Euler factors are bounded by \((1-2/p)^{-2}\). The exceptional zero-branch factor is \(173/75\) at \(p=5\) and less than \(2\) at \(p\ge13\). The affine factors \(k_0\pm gQ\) are nonzero on native rows: equality would require \(g^2q=24\), impossible since \(3\nmid q\).

The improvement comes in the \((2,4,4)\) Hölder step. The \(Q\) moment satisfies
\[
\sum_{Q\le M}\frac{d_{16}(Q)\sigma_{-1}(Q)^2}{Q}
\ll (1+\log M)^{16}.
\]
Indeed, expand the square over \(a,b\mid Q\), put \(l=[a,b]\), and use \(d_{16}(ln)\le d_{16}(l)d_{16}(n)\). The remaining double sum
\[
\sum_{a,b\ge1}\frac{d_{16}([a,b])}{ab[a,b]}
\]
converges, since each Euler factor is \(1+O(p^{-2})\). The two affine moments still cost \((\log X)^{16}\) before their Hölder powers. The split Euler product contributes the remaining two logarithms. In particular \(B=H/(\log X)^{20}\) is payable at \(O(H/\log^2X)\).

For negative variation, the split at \(Q_0=\sqrt{HX}\) gives \(O(H(H/X)^{1/4})\) continuous mass below \(Q_0\) and \(O_\epsilon(HX^\epsilon(H/X)^{1/4})\) on occupied blocks above it. The first estimate uses \(\sum_{q\le Y} r_{-1}(q)\ll Y\), by counting primitive vectors, and the second uses the literal representation count. I also recovered the uniform Brun lower factor \(1/(4\log v)\). For \(p\ge13\),
\[
1-\frac{4y_p}{p}\ge (1-1/p)^2(1-5/p^2),
\]
and the relative factor at \(5\) is \(35/48\). Mertens and the bound \(\sum_{n\ge13}n^{-2}\le1/12\) give a lower constant at least \((2/3)(35/48)(7/12)\) before the Brun correction. Uniform bin Bonferroni retains a factor at least \(99/100\) for large \(v\), leaving a constant strictly above \(1/4\). Empty blocks therefore contribute the claimed negative variation, with low conductors and endpoint atoms transferred by the \(1\)-Lipschitz property of the negative part. [Split-prime Mertens product](https://doi.org/10.1016/0022-314X(74)90032-8).

### The payable double-high slice

Take the even-matrix, odd-\(q\) strip with \(Z-a_0\asymp T_0=X^{4/5}\), keeping **all Gaussian roots** for each admitted \((g,q)\). Write
\[
B'=\frac{H}{(\log\log X)^{3/4}},\qquad \Lambda=\sqrt{XT_0}/B'.
\]
The frequency conversion is exact:
\[
x=\frac{r'}{2Q},\qquad e_{216dQ}(hr')=e\!\left(\frac{h}{108d}x\right).
\]
Insert a fixed smooth even multiplier \(\chi(\xi/\Lambda)\) supported on \(1<|\xi|/\Lambda<2\). This leaves the two physical radii \(F_Y=\sqrt{(Y-a_0)/q}\), \(Y=Z,Z+H\), and their original paired transform intact.

Over all original \(d\), Poisson summation recombines the inserted band into the literal Brun weight at actual lattice points. The band kernel satisfies
\[
|K_\chi(x)|\ll_N
\sum_{Y=Z,Z+H}\sum_{\pm}(1+\Lambda|x\pm F_Y|)^{-N}.
\]
Since \(q\asymp X\) and \(F_Y\asymp X^{-1/10}\), this implies arbitrary power decay in \(|m-Y|/B'\). The inherited short-interval bound for the **absolute original Brun weight** then gives \(O_\chi(B'/\log v)\) in \(q\)-block \(\ell^1\). The two kernels are continuous, so the original sharp endpoint atoms stay in their separate accounting. [Absolute short-interval bound and endpoint convention](https://github.com/Samsen879/a303656/pull/2353/files#diff-8).

For \(0<\beta\le1/290\), the entire band already lies in Q4’s double-high remainder: \(q\asymp X\), \(n_\tau\ge Q\), and
\[
c_\tau(h)\ge \frac{Q}{|h|}\gg\frac{X}{v^{29}\Lambda}>\frac{H}{(\log X)^{21}}.
\]
For the wider common range \(0<\beta<1/87\), subtract the band’s low-conductor portion. The low-conductor proof is unchanged up to a fixed constant by Abel summation against \(\chi(h/(108d\Lambda))\), whose total variation is uniformly bounded. Thus the band’s genuinely double-high portion costs
\[
O_\chi\!\left(\frac{B'}{\log v}+\frac{H}{\log^2X}\right)
=o(H/\log v)
\]
in \(q\)-block \(\ell^1\). The remaining blocks still have negative variation at least \((2/27-o(1))H/\log v\).

The sharp quadratic countercontrol works on one actual row and uses an entire two-prime residual-conductor block. It obstructs a square-function bound uniform over row selections. Q4’s \(q\)-blocks combine all admitted Gaussian roots and original divisors, so their signed sum still needs a cross-\(q\) estimate. In particular, (SG) remains open.

