# Nonzero cut coefficients in the native unreflected middle band

**The global counts force nonzero grouped endpoint coefficients in the full, unreflected native middle-band family.** This holds separately in phases \(73\) and \(181\), with all three residue signs retained. The transfer uses the positive residue-\(0\) mass to prove that many physical norm-pair groups are present, then recovers those groups from the lower cut.

### Full native family and incidence count

Use the original high-top rows, true dyad anchors, \(H=CX^{2/3}\), \(\beta/2<b<\beta<1/87\), and \(L=1+\log X\). Retain all labels with first norm in
\[
(A,B]=(5X/12,7X/12].
\]
Include every unordered pair of these labels with distinct tops and anchors, both midpoint misses, and
\[
H/\log\log X<|m-n|<H-H/\log\log X.
\]
There is no quotient-lag restriction. Write \(\Gamma_{mn}\), \(m<n\), for the sum of the original signed Brun products over labels with those two norms. All summands in a given group have the same sign because the residue coefficients depend only on \(m,n\bmod5\).

On the reference start interval \(J_0=[A,B-H]\), let \(\Delta_0=|J_0|\) and \(\mu=H/L^2\). The pinned residue-\(0\) first mean and middle-band removal estimates give \(\gg\mu^2\) mean common-start weight from residue-\(0\) pairs, before the midpoint misses. Each row's midpoint \(m+12\) has \(O_b(1)\) eligible prime divisors. The original per-anchor live mass bound \(O(H(1+\log L)/(qL))\) therefore charges both midpoint deletions \(O(\mu^2(1+\log L)X^{-b})\). The surviving positive mass gives
\[
\sum_{m<n}|\Gamma_{mn}|\gg \frac{\Delta_0 H}{L^4},
\qquad
\#\{(m,n):\Gamma_{mn}\ne0\}
 \gg_\varepsilon \frac{\Delta_0 H}{X^\varepsilon L^2}.
\]
For the second bound, each norm has at most \(O_\varepsilon(X^\varepsilon)\) labels by counting the two signed square representations of \(m,m+24\) and their true anchors. Each norm pair thus contributes at most \(O_\varepsilon(HX^\varepsilon/L^2)\) to the start integral. These estimates count nonzero groups. They do not assert a lower bound for the signed sum across groups. [Pinned incidence and weight counts](https://github.com/Samsen879/a303656/blob/19dad4590770741f1e084c2637477cedd0a15218/analysis/a303656-gap24-log-scale-transfer-audit/PROOF.md)

### How the cut detects the groups

Let the lower cut \(U\) vary in \((A,B)\) and the upper cut \(V\) in \((2X/3,3X/4)\). The upper cut lies above every retained norm. The original bulk gate is automatic on this high-top range, so labels with the same norm have the same literal cut support.

Use the even primitive \(\Phi\) from the verified identifiability criterion. Take \(m_*\) to be the largest smaller norm among nonzero groups. In the chamber immediately below \(U=m_*\), all groups with smaller minimum are empty, and groups with greater minimum have zero aggregate coefficient by choice of \(m_*\). Both intervals of every remaining \((m_*,n)\) group are lower-clipped. Its kernel is therefore
\[
\Phi(U-m_*)+\Phi(U-n)-\Phi(n-m_*).
\]
The coefficient of \(\Phi(U-n)\) is exactly \(\Gamma_{m_*n}\). This detects a nonzero grouped endpoint coefficient for every allowed \(H\), including coincident lower and upper atoms.

When \(H\notin216\mathbb Z\), the transfer is stronger. Crossing any smaller norm \(m\) cannot coincide with another row's lower atom, since all norms lie in one phase modulo \(216\). The jump in the coefficient at \(n>m\), measured from the chamber below \(m\) to the chamber above it, is exactly \(\Gamma_{mn}\) with the below-minus-above convention. Each smaller norm with a nonzero group therefore gives a nonzero coefficient in at least one adjacent chamber. There are
\[
\gg_\varepsilon \Delta_0/(X^\varepsilon L^2)
\]
such chambers, since a smaller norm has at most \(O(H)\) partners. [Pinned local identifiability result #3497](https://github.com/Samsen879/a303656/pull/3497)

For the **folded** edge at \(B_0\pm r\), the same cut argument detects the *difference* of the two Brun-weighted lag incidences within a fixed physical norm pair. The global counts used above do not separate those incidences. A nonzero fixed-norm-pair imbalance is the missing input for this nonvanishing argument at the folded edge.

## Offline replay

Stage the exact immutable sources in `INPUTS.txt` preserving the listed paths; run `python3 -I -B /path/to/replay.py` from that input directory. Both phases pass the complete finite control pool. This replay checks the endpoint identities on the control pool; the quantitative incidence estimates are inherited from the pinned proof.
