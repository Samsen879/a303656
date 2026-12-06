# Gap-24: exact projection onto harmonics with a nonunit shared factor

An exact lift identity pays **all harmonics divisible by \(p\) or \(g\)** on the \(q=pgr\) family, after summing over all \(p,g\) pairs. The aggregate is \(O_\xi(a_vX^{329/500+\xi})=O_\xi(a_vHX^{-13/1500+\xi})\). The same identity isolates the obstruction for the joint unit groups. Their aggregate retains the native signed lift with coefficient \((1-1/p)(1-1/g)\).

### Exact aggregation over harmonic groups

Use the previous prime scales \(p\asymp X^{7/125}\), \(g\asymp X^{21/100}\), \(r\asymp X^{67/500}\), with \(B=X^{2/5}\). **Require \((W,q)=1\) on every CRT sheet.** This holds on the stated family for the original Brun word sheets, whose additional primes are at most \(X^{1/128}\).

Write \(q=su\), with \(s\in\{p,g,pg\}\). On a sheet \(b=b_0+Wt\), let \(t_q\) be the determinant residue modulo \(q\). For either literal branch endpoint put
\[
x_i=\frac{F_i-b_0}{Wq}-\frac{t_q}{q},
\qquad b_0+Wt_q\equiv-k\bar c\bmod q,\qquad k=24/d
\]
in bottom-row gcd fibre \(d\). Filter the midpoint sawtooth series to \(h\equiv AW\eta(q)\bmod s\), where \(\eta(q)\) is a unit modulo \(s\). Taking \(\eta(q)=r^2\) recovers the previous \(g\)-groups up to a fixed relabeling on each sheet.

The root-of-unity filter shifts \(x_i\) by \(j/s\). The shifted lattice points satisfy \(bc\equiv-k\bmod u\), and their lift address is
\[
D_s(b,c)=\frac{bc+k}{u}\bar c\bmod s.
\]
Indeed, the shift index is \(j\equiv-\bar W D_s\bmod s\), so the filter phase is \(e_s(A\eta(q)D_s)\). This phase is independent of \(W\). Consequently the **original signed word coefficients can be combined at each virtual point before taking absolute values**. If \(V_{s,t}\) is the resulting signed midpoint count at address \(\eta(q)D_s=t\), then the exact grouped coefficient is
\[
T_{s,A}=\frac1s\sum_{t\bmod s}e_s(At)V_{s,t}
       -1_{A=0}\mathcal M_s ,
\]
where \(\mathcal M_s\) is the original orbital mean. The identity holds on each smoothing ray. Midpoint endpoints count each equality atom with weight \(1/2\). The literal \((U,V]\) convention restores \(+\tfrac12\) at \(V\) and \(-\tfrac12\) at \(U\). The native corrections cost \(O_\xi(a_vX^\xi)\) by the two norm representation bounds. [Pinned endpoints, smoothing, and orbital mean](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md)

### Aggregate cost versus \(H\)

At a virtual point the top entry \(a=(24/d+bc)/q\) has denominator dividing \(s\). Multiplying both top entries by \(s\) gives integer norm arguments \(4s^2m\) and \(4s^2(m+24)\). The primes in each word are units at \(s\). The two original phase gates and the local Brun factors therefore read on the same rational matrix modulo \(W\). The original divisor envelope applies with these two integer norm arguments and gives \(O_\xi(a_vX^\xi)\) per virtual point.

For a fixed \(q\), cut the \(c\)-interval into \(O(s)\) blocks of length \(u\), and count the virtual progression \(bc\equiv-k\bmod u\). Short-lag completion with harmonic cutoff \(u^{1/4}\) and lag cutoff \(u^{1/2}\) costs \(u^{3/4+\xi}\) per block. The normalized curvature is bounded by \(Y u^{7/4}/B^3\le O(1)\), with \(Y=\sqrt X\). The literal width contributes \(O(sH/Y)\) per \(q\). Dividing by \(s\) and summing over all the moduli gives
\[
O_\xi\!\left(a_vX^\xi\left[\frac{HB}{Y}+B(B/s)^{3/4}\right]\right).
\]
This is a positive virtual-support estimate applied to the exact signed filter. The original orbital mean fits the first term. [Pinned squarefree short-lag completion](https://github.com/Samsen879/a303656/blob/74095f57a0d9edd2a633903f39c5fac0a8294822/analysis/gap24-fixed13-critical-paired-shell/README.md)

| Divisibility sector | Aggregate exponent |
|---|---:|
| \(p\mid h\) | \(329/500=2/3-13/1500\) |
| \(g\mid h\) | \(17/30\) |
| \(pg\mid h\) | \(17/30\) |

The same bounds hold with a fixed smooth critical-band cutoff \(\chi(h/(WF_*))\), \(F_*\asymp BY/H\), after the full \(\ell\)-completion is reunited. Fourier inversion of \(\chi\) shifts both top-coordinate endpoints by \(qt/F_*\), independently of \(W\). Their difference and \(c\)-derivatives stay unchanged. Integrate the virtual-support bound against \(|\widehat\chi(t)|\); rapid decay pays the shifts larger than \(X^{1/12}\).

For the joint unit groups, the exact multiplier at address \(t\) is \(c_{pg}(t)/(pg)\). Expanding
\[
c_{pg}(t)=(p1_{p\mid t}-1)(g1_{g\mid t}-1)
\]
leaves the native count \(V_{pg,0}\) plus the three smaller virtual averages just paid. The native address stays zero under every \(r^2\) rotation. On a single native row at an equality endpoint, the critical \(h\)-block can also be chosen so that the paired sine terms have the same sign on every smoothing ray. Its \(g\)-group sum is of order \(g/h\). This is an obstruction to a distribution-free square-root gain across \(A\). The remaining step is cancellation of the signed native lift across rows or moduli. The previous restricted interior-\(\ell\) estimate still has aggregate exponent \(2293/3000>2/3\).

## Short replay
Run `python3 -I -B replay.py | cmp - receipt.txt`. The replay verifies the finite algebraic controls, not the asymptotic theorem. The theorem is for the stated (q=pgr) scale and unit CRT sheets; it is not a pointwise all-window Boolean bound.
