# A non-isometric two-row temporal compensation at the native Gap-24 lag

At a fixed \(B_0\), a non-isometric two-row pairing **can preserve the literal small-\(t\) signed mean for a particular real window**. It need not preserve either row’s endpoints. Equal Brun weights and equal physical overlap alone are insufficient.

The native replay below verifies both conclusions in phases \(73\) and \(181\) separately. It constructs genuine pairs at \(B_0-r\) and \(B_0+r\), with true anchors \(41,73\), both midpoint misses, and identical adverse rational Brun products. The lag center and grid origin are set from the pencil denominators before selecting the rows or the cuts.

### Exact two-row statement

For the actual clipped supports \(I,I'\), the factor in the literal \(|Ht|\le1/4\) coefficient is
\[
K(I,I')=\int_I\int_{I'}
\frac{\sin(\pi(z-z')/(2H))}{\pi(z-z')}\,dz'\,dz .
\]
For two intervals sharing one endpoint and having lengths \(s,s+g\le H\), write this as \(K(s,g)\). Reflection of both intervals takes a common lower endpoint to a common upper endpoint with the same \(K\). For fixed \(s\), increasing \(g\) strictly increases \(K\), since the kernel is at least \(1/(\pi H)\) for distances at most \(H\). In particular,
\[
K(s,g_2)-K(s,g_1)\ge \frac{s(g_2-g_1)}{\pi H}.
\]

The native pairs have gaps \(H/8<g_1<g_2<H/2\) with \(g_2-g_1>H/8\). Choose the actual lower cut \(U=m_{l_1}-H/2\) for the first pair and the actual upper cut \(V(s)=m_{r_2}-H+s\) for the second. In the common window \(J(s)=[U,V(s)]\), the first pair is lower-clipped to lengths \(H/2,H/2+g_1\). The second is upper-clipped to lengths \(s+g_2,s\).

- At \(s=H/2\), both physical overlaps are exactly \(H/2\), yet the temporal factors differ by more than \(H/(16\pi)\). Because the rational Brun products agree, their signed lag coefficients differ by more than \(3w_{41}w_{73}H/(16\pi|J(H/2)|)\).
- At \(s=H/4\), the second factor is less than \(3H/32\), while the first exceeds \(5H/(16\pi)>3H/32\). Continuity and strict increase in \(s\) give a unique \(s_*\in(H/4,H/2)\) at which the two factors agree exactly. At this cut the two pairs cancel in their contribution to \(A_{B_0+r}-A_{B_0-r}\), with distinct physical overlaps.

This is a **two-pair, common-start mean identity** at one real cut. The two live start supports are disjoint, so their contributions cannot cancel at each start. The full-pool fixed-lag sum remains open. [Original physical window and Brun inputs](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md)

## Offline replay

Stage the immutable sources from `INPUTS.txt` preserving the listed paths. From that input directory, run `python3 -I -B /path/to/replay.py`; both phase checks must pass. The checker certifies the endpoint inequalities and disjoint live supports. The unique interior cut is obtained by continuity and does not require numerical quadrature.
