I obtained a deterministic bound on **persistent signed deviations** of the centered insertion sum. At the prime cutoff and threshold used in the almost-every-start theorem, a fixed-width, fixed-sign run has length at most \(O_v(X^{7/9}(\log X)^{-1/2})\). The argument also gives a local averaged Boolean lower bound. It leaves open the every-start bound and runs in which the offending width, phase, or prime subset changes with the start.

### Local signed estimate

Fix \(v\ge5\), one of the original phases \(\alpha=73,181\bmod216\), and \(H\) in a fixed compact band of positive multiples of \(X^{2/3}\). Write \(S_\alpha\) for the actual weight in \((Z,Z+H]\), \(D_\alpha=S_\alpha-M_\alpha(H)\) for its discrepancy from the base constant term, and
\[
C_{\alpha,p}
=I^{(1)}_{p,0}+I^{(1)}_{p,24}-\frac{2S_\alpha}{p+1}.
\]
Let \(J=[a,a+L]\subset[X/3,X]\), with \(H\le L\). Choose a fixed nonnegative smooth function \(\psi\) of integral one supported inside \((0,1)\), and write \(\langle\cdot\rangle_J\) for averaging with density \(\psi_J(Z)=L^{-1}\psi((Z-a)/L)\). For any fixed finite set \(\mathcal P\) of split primes above \(v\), with \(N=|\mathcal P|\),
\[
\frac{|\langle D_\alpha\rangle_J|+
 \left|\left\langle\sum_{p\in\mathcal P} C_{\alpha,p}\right\rangle_J\right|}{H}
\ll_{v,\psi}
(1+N)\left(\frac{X}{L^{3/2}}+X^{-25/64}\log X\right).
\tag{1}
\]
Both phases satisfy the same bound. The averaged arithmetic even-newspace pairing for a fixed ray subset satisfies the corresponding bound with \(N\) in place of \(1+N\). This uses its spectral projection on the neighbor cover.

The gain comes from putting the two endpoint integrals in the same variable. For the disk transform \(h_{r(Y)}(t)\), where \(2\cosh r(Y)=Y/6+2\), the transform of the averaged **literal** annulus is
\[
\int [\psi_J(Y-H)-\psi_J(Y)]h_{r(Y)}(t)\,dY .
\tag{2}
\]
The difference of start weights has \(j\)-th derivative of \(L^1\)-norm \(O_j(H/L^{j+1})\). On its support \(r'(Y)\asymp X^{-1}\) and the higher derivatives have the corresponding powers of \(X^{-1}\). For \(t\ge1\), write the disk transform as the two oscillations with amplitude \(O(\sqrt X\,t^{-3/2})\), plus \(O(\sqrt X\,t^{-5/2})\). Integration by parts in \(Y\) bounds the leading contribution to (2) by
\[
O_A\!\left(\sqrt X\,\frac HL\,t^{-3/2}
                   (1+tL/X)^{-A}\right),
\]
and the remainder by \(O(\sqrt X(H/L)t^{-5/2})\). The unit-width spectral variation bound \(O(1+t)\) from the preceding result is uniform on these covers and remains valid after orthogonal spectral projection. Summing unit bands costs \(O(HX/L^{3/2})\). For bounded and exceptional nonconstant parameters, integrating the spherical function across the original annulus gives \(O(HX^{-25/64}\log X)\). [Petridis–Risager, disk transform](https://arxiv.org/pdf/1408.5743), [Sarnak, congruence spectral gap](https://web.math.princeton.edu/sarnak/baltimore.pdf)

For \(C_{\alpha,p}\), the neighbor-cover constant term cancels \(2S_\alpha/(p+1)\) in the exact orbital formula. For the base discrepancy, subtract the base constant term. The coarse weights are fixed and there are finitely many anchors for fixed \(v\). These facts give (1). Since (2) averages the exact half-open intervals, there is no endpoint approximation in this argument.

### What this rules out deterministically

Suppose throughout \(J\), for one fixed width and phase and one fixed prime subset, either
\(\sum_{\mathcal P}C_{\alpha,p}\ge\tau S_\alpha\) or
\(\sum_{\mathcal P}C_{\alpha,p}\le-\tau S_\alpha\), with \(0<\tau\le1\). Once \(L\gg_v X^{2/3}\), (1) on the base alone gives \(\langle S_\alpha\rangle_J\gg_v H\). Therefore, provided \(N X^{-25/64}\log X=o(\tau)\),
\[
L\ll_{v,\psi} X^{2/3}(1+N/\tau)^{2/3}.
\tag{3}
\]
The base discrepancy alone has the analogous cap \(O_v(X^{2/3}\tau^{-2/3})\) at threshold \(\tau H\). A run with \(|D_\alpha|\ge\tau H\) has a fixed sign when \(\tau H\gg X^\varepsilon\) for some fixed \(\varepsilon>0\), since the jump at any real start is \(O_{v,\varepsilon}(X^\varepsilon)\). The same observation applies to a fixed aggregate at threshold \(\tau H\) when its primes are at most \(X\).

For all split primes through \(P=X^{1/6}(\log X)^{1/8}\) and \(\tau=(\log X)^{-1/8}\), (3) is \(O_v(X^{7/9}(\log X)^{-1/2})\). The total exceptional measure from the earlier theorem was \(O_v(X\log\log X/(\log X)^{3/8})\). The new bound concerns a contiguous persistent deviation for a fixed test. It gives no bound of this length on a run defined by the union of all bad tests.

### Boolean consequence of #2295

On the previously proved good set, uniformly over all critical widths and simultaneously in both phases,
\[
\boxed{\displaystyle
B_\alpha(Z,H)\gg_{v,F_-,F_+}
\frac{H}{(\log X)^{2\log 2}}.}
\]
Here \(B_\alpha\) counts distinct integers \(m\) in the original phase and window for which both remainders are sums of two squares. The actual first moment satisfies \(S_\alpha\asymp_v H\) there. The proved bound \(\mathbb E_U\omega_{>v}\le2\log R+O_v(1)\), with \(R=\log X/\log v\), and the all-powers identity of #2295 give \(\mathbb E_U\log U_m\le2\log2\log R+O_v(1)\). Jensen gives \(B_\alpha\ge S_\alpha\exp(-\mathbb E_U\log U_m)\). This removes the stretched factor in the almost-every scope. The resulting power \(2\log2\) is greater than \(1\). [#2295, actual entropy and all split powers](https://github.com/Samsen879/a303656/pull/2295/files)

There is also a **local averaged** version. Fix \(0<\eta\le1/6\), use \(P=X^\eta\), and take \(L\gg_v X^{2/3}(1+\pi(P))^{2/3}\). Then
\[
\langle B_\alpha(Z,H)\rangle_J
 \gg_{v,\eta,F_-,F_+}\frac{H}{(\log X)^{2\log 2}}.
\tag{4}
\]
Indeed, \(\bar S=\langle S_\alpha\rangle_J\asymp_v H\), and (1) bounds the signed aggregate through \(P\) by \(O_v(H)\). Under the joint probability on \((Z,m)\) with density \(\psi_J(Z)U_m/\bar S\) on the actual window and phase, the first-insertion identity bounds the mean distinct-prime count through \(P\) by \(4\sum_{v<p\le P,\ p\equiv1(4)}1/(p+1)+O_v(1)\), dropping the nonnegative second insertions. Above \(P\) there are \(O_\eta(1)\) factors pointwise. Apply the #2295 higher-power bound and Jensen on this joint measure, where \(\mathbb E[1/U_m]=\langle B_\alpha\rangle_J/\bar S\). Thus every such \(J\) contains a start with the displayed Boolean lower bound, separately for each phase. Choosing the smallest critical width gives a single start for all larger widths in the band for that phase, by monotonicity of the Boolean count.


### Independent finite replay and limits

`python3 -B verify.py` independently factors the two genuine phases and checks exact half-open endpoint averaging against a physical window sweep with a compact polynomial test density. It does not claim finite tests prove the spectral estimates. The persistent-run conclusion is only for one fixed width, phase and prime subset with fixed sign. The Boolean estimate is local averaged or almost everywhere, not H/log X in each critical window.
