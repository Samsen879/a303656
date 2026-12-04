# Exact shared-prime Kloosterman balance and its native obstruction

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. This isolates the prime-p factor, not the signed aggregate over the complementary v or the full conjecture.

The shared inverse classes admit an exact balance identity. They also give a native obstruction to using that identity without controlling the complementary moduli. Distinct squarefree long moduli can carry **identical prime-\(p\) completion factors throughout a common stationary band**, even after the literal endpoints are paired and the original smoothing is applied.

### Exact balance identity

Work on the primitive sheet \(c=1+Mj\), \(q=pv\equiv1\bmod M\), with \(M=216\cdot13^2\) and \(k=24\). The top coordinate is \(b=b_0+Mt\), where \(b_0=199\) or \(37\) for phases \(73\) or \(181\), respectively. The determinant gives \(t\equiv(-k\bar c-b_0)\bar M\bmod q\). Complete \(e_q(ht)\) against \(e_q(\ell j)\), with the **difference** of the two literal endpoint exponentials as the weight. At the shared prime, write \(\theta=\overline{vc}\bmod p\), the inverse coordinate used in #3694. The complete local factor is
\[
e_p\!\left(-\bar M\bar v(hb_0+\ell)\right)K_p(\lambda\ell),
\qquad
K_p(z)=\sum_{x\ne0}e_p(x+z/x),\qquad
\lambda=-hk\,\bar M^2\bar v^2 .
\]
Indeed, the phase before changing variables is \(-hk\bar M\theta+\ell\bar M\bar v^2/\theta\), plus the displayed constant. The CRT calculation can be made on each compatible unit sheet of an original Brun word, with its actual coefficient carried through linearly. [Pinned inverse-color construction](https://github.com/Samsen879/a303656/blob/e6178401421b6053558aca219b59d626017e1ea4/analysis/gap24-joint-squarefree-inverse-coloring/README.md)

For \(\lambda,\mu\ne0\bmod p\), orthogonality in \(\ell\) imposes \(y=(\mu/\lambda)x\). Since \(K_p(0)=-1\), this gives
\[
\sum_{\ell\ne0} K_p(\lambda\ell)\overline{K_p(\mu\ell)}
=p^2\,1_{\lambda=\mu}-(p+1).
\]
Thus, for coefficients \(b_\lambda\) fixed across a complete frequency period, with \(\bar b=(p-1)^{-1}\sum_\lambda b_\lambda\),
\[
\sum_{\ell\ne0}\left|\sum_\lambda b_\lambda K_p(\lambda\ell)\right|^2
=(p-1)|\bar b|^2+p^2\sum_\lambda|b_\lambda-\bar b|^2.
\]
Equal aggregate weights give exactly \(\bar b\) at each nonzero frequency. Every centered direction has norm multiplier \(p\). The balance required here is equality of the **signed coefficients in \(\lambda\)**, after including the complementary completion and the endpoint weight. Equal color sizes alone give no such identity.

### The obstruction occurs at the physical endpoints

Take the least prime \(p\in[P,2P]\), \(P=X^{7/125}\), and squarefree \(v\equiv1\bmod p\), \(pv\equiv1\bmod M\), with \(5B/4\le pv\le63B/50\). Möbius inversion in this unit progression gives \(\gg B/P^2\) such \(v\), with error \(O(\sqrt{B/P})\). All these moduli are assigned to the same \(p\) and have identical local factors, including the CRT scalar, at a common \(h,\ell\) in either original phase.

For \(h\asymp MB\sqrt X/H\) with a sufficiently small fixed multiplier and \(p\nmid h\), put \(L=h\sqrt X/B\asymp X^{1/3}\). On \(1/2\le c/q\le3/5\), the literal endpoints satisfy
\[
F_\pm(qr;m)=\pm2\sqrt m(1+r^2)^{-1/2}
   +O_{C^4}(B^2/\sqrt X).
\]
The common band \(0.58\le |\ell|B/(h\sqrt Z)\le0.59\), with the sign chosen for each branch, lies strictly inside the stationary slopes \(\ell=-hF_\pm'(c;Z)\) for every one of these \(q\). It contains \(\gg L/p\) complete \(p\)-periods.

On a smoothing ray with physical levels \(U,V\), factor the paired weight at \(Z\). The remaining amplitude is \(e(-T_V)-e(-T_U)\), where \(T_m=h(F_\pm(c;m)-F_\pm(c;Z))/(Mq)\). The original radial displacement gives \(V-U\asymp H\). The choice of \(h\) gives \(|T_m|<1/10\) and a fixed-sign \(T_V-T_U\) bounded away from zero. After multiplication by \(i\) and the branch sign, the amplitude has positive real part bounded away from zero, including after the four-disk average. Stationary phase gives normalized completion coefficient of magnitude \(\asymp L^{-1/2}\) on that band. Passing from the progression sum to its integral by fourth-order Euler–Maclaurin costs \(O(1+q(L/q)^4)=o(q/\sqrt L)\) before normalization. Consequently the squared mass of the paired coefficient times the local prime factor is \(\asymp p\) over this band. Replacing that factor by its zero-frequency value \(-1\) would give \(\asymp1\).

This uses literal \(H=CX^{2/3}\) and holds at every original real start on the stated sheet. For \(x_m=(F_\pm(c;m)-b_0)/(Mq)-t/q\), the exact counts are \(\lfloor x_V\rfloor-\lfloor x_U\rfloor\) on the positive branch and \(\lceil x_U\rceil-\lceil x_V\rceil\) on the negative branch. Their Fourier formulas retain the respective \(+\tfrac12 1_{x\in\mathbb Z}\) and \(-\tfrac12 1_{x\in\mathbb Z}\) corrections to the midpoint value. The remaining pointwise problem is to control the centered \(\lambda\)-coefficients with their complementary factors, original Brun weights, and endpoint atoms. The local identity gives no estimate for that aggregate. [Pinned literal endpoints and smoothing](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md)



### Scope and independent replay

Expanding the prime-p orthogonality explicitly gives the full-frequency Gram matrix with diagonal p(p−1) and off-diagonal −p. Removing the frequency zero term subtracts one from each entry, as stated. A stationary-band lower comparison is deliberately made with one modulus's physical coefficient times the local p-factor, not with the full prime-pv completion factor. The stationary band occupies many full periods modulo p, so the norm formula applies even though the physical coefficient varies: use its uniform lower and upper constants on that band. The constructive family selects v=1 mod p, but the finite replay deliberately uses two distinct squarefree v with the same, not necessarily 1, unit residue. This demonstrates equality of the actual local factors including their scalar; no equivalence to the full signed moduli is assumed.

Run `python3 -I -B replay.py | cmp - replay.out`. The exact verifier controls finite prime-field Gram entries, slopes on two actual moduli, CRT scalar phases, and both phases and branches with literal endpoint inclusion. It does not numerically verify the asymptotic stationary-phase comparison. The ratio of order p in squared mass compares the true local factor with a replacement by its zero-frequency value, not two signed full-spectrum sums.
