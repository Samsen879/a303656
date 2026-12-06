The full fixed omitted-conductor refund has a **strictly positive infimum** on the required real half-line. An explicit block with retained cofactors above \(10^6\) gives a weighted physical refund greater than **\(3\times10^{-64}\)** after endpoint errors, uniformly for every real \(X\ge2^{2^{75}}\). This rules out extending the \(2,3,5\) zero-infimum argument to the full projection. The certified gain is far below the \(4.704\times10^{-16}\) required by the tested allocation.

### Transport through a missing target residue

Keep the actual finite-prefix profile \(J\), full low-history modulus \(r\), and adaptive weight \(b=1-t^2/T^2\). For a prime \(p\nmid rd\), suppose the literal labels \(3^c+5^d\) never take the value zero modulo \(p\). Write \(F_d=U_d^rJ_{rd}\) for the projection layer indexed by \(d\) relative to \(r\). Then the omitted mixed layer satisfies the exact identity
\[
F_{pd}(n_{rd},0)=-\frac{\chi_p(-1)}p\,F_d(n_{rd}).
\]
Indeed, at target zero the centered local norm kernel is \(-\chi_p(-1)/p\) for **every** label. It factors out before the retained projection is applied. This uses the same exponent labels in all coordinates.

The \(p\)-layer has mean zero in its \(p\)-coordinate. Among mean-zero vectors of length \(p\) with one prescribed entry \(v\), the squared probability norm is at least \(v^2/(p-1)\), by Cauchy–Schwarz on the other entries. Since \(b\) is fixed over those \(p\)-lifts,
\[
\boxed{\displaystyle
  \langle bF_{pd}^2\rangle
  \ge \frac{\langle bF_d^2\rangle}{p^2(p-1)}.}
\]
More precisely, the right side is the exact energy of the projection onto the centered contrast for target zero. The remaining energy is nonnegative. Thus retained **weighted** energy can feed an omitted mixed conductor without replacing the weight by its mean.

### A block beyond the previous cofactor bound

Put \(Y=10^6\) and \(Z=21\cdot2^{69}\). Use every pair of primes
\[
Y<\ell\le2Y,\qquad Z<p\le2Z,\qquad \ell,p\equiv11\pmod{60}.
\]
Here \(\ell\) is retained by \(q=\operatorname{lcm}(1,\ldots,Z)\) and exceeds the previous cofactor ceiling \(Y\). At each of these primes, \(3\) and \(5\) are quadratic residues and \(-1\) is a nonresidue. Hence no literal label, at any exponent pair, is zero there. Applying the transport twice gives
\[
\langle bF_{p\ell}^2\rangle
\ge
\frac{\langle bJ_r^2\rangle}
{p^2(p-1)\ell^2(\ell-1)}.
\]
The layers for distinct pairs are orthogonal under \(b\), and each requires the retained prime \(\ell>10^6\).

The starting energy has a uniform lower bound. At the tested \(w=17/100\), \(b\ge3/4\) wherever \(\kappa S_Y\ge2w\). The certified eleventh inverse moment bounds the complementary probability by \((15/2)(2w)^{11}\). Since \(J_r\) has mean one and squared norm at most \(\|\nu_r\|_2^2<27/5\), Cauchy–Schwarz shows that more than \(49/50\) of its mean lies on the good set. A second application there gives
\[
\langle bJ_r^2\rangle>\frac34(49/50)^2>\frac{18}{25}.
\]
This uses the actual weighted history and holds for every literal prefix. N1 adaptive weight and inverse moments

In the residue class \(11\bmod60\), Bennett–Martin–O’Bryant–Rechnitzer give \(\theta(2Z)-\theta(Z)>Z/17\) by Theorem 1.2, and \(\theta(2Y)-\theta(Y)>Y/18\) by Corollary 1.7. Using \(\log(2Z)<52\) and \(\log(2Y)<15\), the summed lower bound is
\[
\frac{18/25}{64\cdot17\cdot52\cdot18\cdot15\,Y^2Z^2}
>3.067\times10^{-64}.
\]
All multipliers \(p\ell\) lie inside the fixed projection cutoff. The existing termwise lattice and residue-count transfer charges less than \(2^{-220}\) on the original \(X<n\le2X\) window, leaving more than \(3\times10^{-64}\) in raw-square refund units. [Explicit AP bounds](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf) · Shaped lattice transfer

Run `python3 -I -B verify.py` for the exact arithmetic and finite controls.

A small native control uses \(X=10^6\), \(r=216\), and the literal prefix lengths \(12,8\). At \(179\bmod216\), \(J_r=3/4\). For the mixed layer at \(59\cdot71\), its value at the two zero target coordinates is exactly \(3/16756=(3/4)/(59\cdot71)\), as the transport identity predicts.

The missing-residue contrast proves uniform positivity. A refund at the required scale still needs substantial energy in the remaining contrasts. No new onset is certified, and no GitHub changes were made.
