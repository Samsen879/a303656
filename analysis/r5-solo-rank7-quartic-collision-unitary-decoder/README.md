# Four-factor decoder for normalized quartic collisions on the literal rank-7 C

**A regular collision of the normalized quartic value splits into four pairwise coprime gcds.** For the literal \(C\), a collision between sufficiently short parameters outside the four rational symmetries would therefore give a proper unitary divisor. I verified both a nonzero collision on literal \(C\) above the height bound and a mixed collision on a control modulus using the literal quartic. Neither yielded a divisor of \(C\). **Literal \(C\) remains UNKNOWN.**

### Four-factor collision identity

Use the frozen conic seed \(y=Y_0,\ z=Z_0\), with \(y^2+Pz^2=M\). Write \(Y,Z,W,\Delta\) for the parametrization in the preceding turn, and use primes for their values at a second parameter \((u,v)\). For the first parameter \((s,t)\), define
\[
\begin{aligned}
B&=su-Ptv,& J&=sv+tu,\\
L_0&=sv-tu,& L_1&=su+Ptv,\\
L_2&=PzJ-yB,& L_3&=zB+yJ .
\end{aligned}
\]
Then
\[
ZW'-Z'W=2L_0L_2,\qquad ZW'+Z'W=2L_1L_3.
\]
Since \(\Delta=4PZ^2-3MW^2\), this gives the exact homogeneous identity
\[
\Delta W'^2-\Delta'W^2=16P L_0L_1L_2L_3.
\]

Let \(n\) be any modulus coprime to \(2PMYZW W'\). At most one \(L_j\) can vanish at each prime dividing \(n\). A zero from each of the two displayed products would force \(2ZW'=0\). Within the first product, \(L_0=0\) makes the parameter pairs proportional, so \(L_2\) is a nonzero multiple of \(-Y\). Within the second, \(L_1=0\) makes \((u,v)\) proportional to \((-Pt,s)\), so \(L_3\) is a nonzero multiple of \(Y\). Consequently
\[
\gcd(n,\Delta W'^2-\Delta'W^2)
=\prod_{j=0}^3\gcd(n,L_j),
\]
and the factors on the right are pairwise coprime. In a full collision each prime power of \(n\) goes to a single factor. The four labels correspond to the four independent sign choices for \((Y/W,Z/W)\).

### Consequence on literal \(C\)

Let \(H=\max(|s|,|t|,|u|,|v|)\). The four absolute values are bounded by \(H^2\) times
\[
2,\quad 1+P,\quad 2P|z|+(P+1)|y|,\quad (P+1)|z|+2|y|.
\]
The exact replay gives:

- For \(H\le16{,}491{,}855{,}671{,}947\), every regular collision modulo \(C\) has a zero \(L_j\) over the integers. It comes from one of the rational symmetries.
- For \(H\le\lfloor\sqrt{(C-1)/(2P|z|+(P+1)|y|)}\rfloor\), a **304-bit** cutoff, every regular collision with all four \(L_j\ne0\) gives at least two proper unitary factors of \(C\).

The height restriction matters. Taking \(m=\lfloor\sqrt C\rfloor,\ v=\lceil C/m\rceil,\ u=mv-C\) gives an actual regular collision between \((m,1)\) and \((u,v)\). All four \(L_j\) are nonzero, but the height has 416 bits and the gcds are \((C,1,1,1)\). In a separate control on the literal coefficients, a mixed collision modulo \(19^2\,23^2\) gives \((361,529,1,1)\), recovering both full prime powers.


Run `python3 -I -B replay.py` for the literal low-height bounds, actual long collision, rational symmetries, and a control that recovers powers 19² and 23². The three polynomial identities were separately expanded symbolically. This provides an exact conditional factor decoder; neither test factors the original C and its two-square status remains UNKNOWN.

Frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Auxiliary support background: #2340.
