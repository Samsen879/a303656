I obtained a **common start for both phases when the selected prime envelope has small total centering charge**. I also verified a finite obstruction for a larger charge. Over a native interval of \(1{,}035{,}896\) real starts, each phase separately has a start that works for every tested width, but no start works for both phases across that width band. There is a common start at the smallest fixed width.

### Constructing a common start

Fix \(v\ge5\) and an envelope \(\mathcal Q\) of split primes in \((v,P]\), with \(P\le X^{1/6}(\log X)^{1/8}\). Write \(S_\alpha(I)\) for the actual weight on \(I=(z,t]\), \(C_{\alpha,\mathcal Q}(I)\) for the centered first-insertion sum, and
\[
\Gamma=\sum_{p\in\mathcal Q}\frac{2}{p+1}.
\]
Normalize each phase by its own positive base-density constant \(c_{\alpha,v}\), writing \(\widehat S_\alpha=S_\alpha/c_{\alpha,v}\) and \(\widehat C_\alpha=C_\alpha/c_{\alpha,v}\).

For any \(\lambda>0\), every start interval \([a,a+L)\subset[X/3,X]\) with
\[
L>C_vX^{2/3}\left(1+\lambda^{-1}\sum_{p\in\mathcal Q}p^{-1/3}\right)
\]
contains a single \(z_*\) such that, for **both** phases and **every** \(z_*\le t\le2X\),
\[
\widehat C_{\alpha,\mathcal A}((z_*,t])
 \le (\lambda+d)\widehat S_\alpha((z_*,t])
     +(\lambda+\Gamma)\widehat S_\beta((z_*,t]).
\tag{1}
\]
Here \(\beta\) is the other phase and \(\mathcal A\subseteq\mathcal Q\) may vary with the phase and endpoint, subject to omitted centering charge at most \(d\).

To construct \(z_*\), maximize on \([a,2X]\) the sum over both phases of \(\widehat C_{\alpha,\mathcal Q}((a,t])-\lambda\widehat S_\alpha((a,t])\). The established endpoint estimates make this cumulative function negative for \(t\ge a+L\), while it is zero at \(a\). Its maximum is attained in the start interval. Exact additivity across \((a,z_*]\) and \((z_*,t]\) bounds the combined increment. In the other phase, nonnegative stripped insertions give \(\widehat C_{\beta,\mathcal Q}\ge-\Gamma\widehat S_\beta\). Removing primes from the selected phase returns at most \(d\widehat S_\alpha\) in centering charges. These two inequalities give (1).

For all \(H\ge F_0(v)X^{2/3}\) with \(z_*+H\le2X\), the base endpoint estimate gives \(\widehat S_\beta/\widehat S_\alpha\le2\) when \(F_0(v)\) is sufficiently large. Hence \(\Gamma\le\tau/6\) and \(\lambda=\tau/6\) give \(C_{\alpha,\mathcal A}\le\tau S_\alpha\) at the **same start**, for both phases, all those widths, and every subset of \(\mathcal Q\). For \(\tau=(\log X)^{-1/8}\), this covers a growing envelope of \(\asymp\tau\log P\) consecutive top dyadic prime blocks, with required start length \(O_v(X^{7/9}(\log X)^{-19/24})\) at the largest permitted \(P\). The small-charge hypothesis leaves the full prime envelope unresolved.

### Exact obstruction for a common start across widths

Use \(X=10^8\), \(v=5\), the **fixed** envelope \(\mathcal Q=\{13,17,29\}\), and \(\tau=9/5000\). Test every real width \(215444\le H\le230000\) and every real start in \([57701705,58737601)\).

| Start | Worst ratio \(C/S\) over widths, phase 73 | Worst ratio \(C/S\) over widths, phase 181 |
|---|---:|---:|
| 57,701,705 | \(107/49770\) at \(H=230000\) | \(-263/21294\) |
| 58,176,001 | \(-292/122535\) | \(341/7560\) at \(H=228852\) |

The exact minimum over starts of the worse of the two phase maxima is \(1066/563535>9/5000\). Thus each phase has an all-width good start, and their good-start sets are disjoint on this interval. At \(H=215444\) alone, the left endpoint \(57{,}701{,}705\) works in both phases. The minimum actual Boolean counts over the entire tested rectangle are **191** and **196** in phases 73 and 181, respectively.


### Independent replay and scope

`python3 -B verify.py` independently reconstructs both weighted native phases, verifies all 6,136 exact real-start cells and every attainable right prefix, and reproduces the stated discrepancy and Boolean minima. The deterministic common-start theorem assumes a small total charge on the selected prime envelope; the finite counterexample does not close the asymptotic full-envelope problem.
