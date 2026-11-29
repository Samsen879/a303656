The exact leading survivor coefficient for deterministic rows at **\(3,7,19\)** is **\(577/1152\)**, with unrestricted row depths and no outer weights. The three separate marginal optima would give \(13981/27648\) if multiplied. The actual shared exponent phases save an additional **\(133/27648\)**.

There is also a strict phase-dependent restriction. If \(H\equiv1\pmod9\) and the 7-row is required to have low digit zero, the optimum rises by **\(133/207360\)**. Averaging the third ternary digit before joining to row 19 overstates that restricted optimum by another \(266/207360\). The unrestricted optimum happens to survive that incorrect averaging, so checking only the unrestricted answer would miss the error.

## Finite reduction for any fixed set of rows

Let \(S_H\) consist of the distinct shifts \(h=3^c+5^d<H\), and let \(C,D\) count the powers of 3 and 5 at most \(H\). A deterministic row \(a_p\bmod p^e\) excludes \(h\) if the residue of \(a_p-h\) has odd valuation below \(e\). A zero residue survives. Legality requires that the row preserve \(H\).

Fix a set \(I\) of deterministic inert primes and a disjoint finite set \(P\) of outer inert primes. For each outer row \(\ell\), weight a shift by its probability of surviving a uniformly drawn legal row modulo \(\ell^2\), divided by the survival probability when \(\ell\nmid H-h\). Write \(K_*(H)\) for the infimum of this normalized survivor mass over all legal deterministic rows and depths.

Here is a finite recipe for its leading coefficient. For each base \(b\in\{3,5\}\) and \(p\in I\), let
\[
U_{p,b}=\max_{q\in I\cup P,\ q\ne p}v_p(\operatorname{ord}_q b),
\qquad
t_p=\min_{b:\,p\nmid b}\left(s_{p,b}+U_{p,b}\right),
\qquad
s_{p,b}=v_p\!\left(b^{\operatorname{ord}_p b}-1\right).
\]
Use eventual period 1 when \(q\mid b\), and maximum 0 for an empty set. Keep the deterministic residues modulo \(p^{t_p}\) and the full outer residues modulo \(\ell^2\). The common exponent grid on each axis is the lcm of those eventual periods and the \(p^{U_{p,b}}\).

For each cell of that grid and each legal tuple of low residues, multiply the outer weights by these deterministic survival factors:

| Comparison with the row modulo \(p^{t_p}\) | Factor |
|---|---:|
| First different digit at an even index, starting at zero | \(1\) |
| First different digit at an odd index | \(0\) |
| Match, \(t_p\) odd | \(1/(p+1)\) |
| Match, \(t_p\) even | \(p/(p+1)\) |

Let \(\mathcal C(H)\) be the minimum average over the finite grid. If \(s=|I|\ge1\), then uniformly in the genuine endpoint phase,
\[
\boxed{\displaystyle
\frac{K_*(H)}{CD}=\mathcal C(H)+
 O_{I,P}\!\left((\log(2H))^{-1/(s+1)}\right).}
\]
Low-residue restrictions, such as fixing the 7-row to zero modulo 7, can be imposed directly in the finite minimum.

**Why the reduction works.** Beyond \(q\), the order modulo \(q^e\) gains only powers of \(q\). Thus no other row reads the \(p\)-part of a base’s exponent above \(U_{p,b}\). After conditioning on the common grid, those higher parts at different primes are independent by exponent CRT. For a base attaining the minimum in \(t_p\), varying its free \(p\)-part ranges over the entire coset above its residue modulo \(p^{t_p}\). Indeed, if \(L\) is the conditioned period for that base, then \(v_p(L)=U_{p,b}\), and binomial lifting gives \(v_p(b^L-1)=t_p\). Holding the other base fixed therefore leaves the sum uniform in the same coset. A matching cell has finite-depth survival
\[
1-(1-1/p)\sum_{\substack{t_p\le j<e\\j\ {\rm odd}}}p^{t_p-j}.
\]
Its limit gives the table. Every legal low row admits a legal lift, using the exact endpoint when the low prefix matches \(H\).

For the passage to growing \(H\), cap each depth at \(t_p+\lceil\log_p(\log(2H))/(s+1)\rceil\). Any deeper row can remove extra mass only in its matching prefix at the cap. Fix the exponent of the other base. The matching condition occupies at most one residue class modulo the capped order of the base attaining \(t_p\). The relative cost is therefore \(O_{I,P}(p^{t_p-e}+1/\log(2H))\). This is the fixed-outer-panel version of the preceding depth argument. At the chosen caps the full periods on each axis are \(O_{I,P}((\log(2H))^{s/(s+1)})\), giving the claimed box error, including the initial nonunit segment.

Distinct shifts give the same coefficient. To see the needed error bound, divide the rectangle into the two regions where one summand dominates the other by at least \(1/\epsilon\), and their complement. The complement has \(O((C+D)\log(1/\epsilon))\) labels. Each dominance region is injective by disjoint short intervals around the dominant powers. A cross-region collision requires \(\|c\log_5 3\|\le\log_5(1+\epsilon)\). For \(1\le k\le m\), the integer inequality \(|3^k-5^j|\ge1\) gives \(\|k\log_5 3\|\gg 3^{-m}\). Taking \(\epsilon\) a sufficiently small constant times \(3^{-m}\) allows one such \(c\) per block of \(m\). With \(m\asymp\sqrt{\log H}\), duplicate loss and the dominance complement are \(O(CD/\sqrt{\log H})\). Only \(O(C+D)\) labels are lost at the upper boundary. The fixed outer weight is bounded, so these deletions preserve the displayed error.

## Exact calculation for \(3,7,19\)

The orders at the three rows give \((t_3,t_7,t_{19})=(3,1,1)\). In particular, \(5\) has order 9 modulo 19. Thus the 19-row reads the exponent digit that fixes the third ternary digit of \(5^d\). The common grid is \(c,d\bmod18\). For example, the phases \(d=0,6,12\) have the same residue \(5^d\bmod9\), but their residues modulo 27 are \(1,19,10\). At \(c=0\bmod18\) their 19-row labels are \(2,8,12\).

For low rows \(a\bmod27\) and \(b\bmod7\), form the 19-bin histogram \(T_z\) of the \(18\times18\) grid. Use integer weights four times the 3-survival factor and eight times the 7-survival factor. The exact best numerator after using row 19 is
\[
20\sum_zT_z-19\max_z T_z
\]
over denominator \(207360\). Every 19 low digit is available, including the endpoint’s own low digit via its exact lift. The replay checks all 27 endpoint phases. Every optimum has \(\sum T_z=5535\) and \(\max T_z=360\). Thus the third row exploits a heavier bin while preserving the optimal two-row survivor mass \(205/384\).

| Scope | Exact normalized coefficient |
|---|---:|
| \(3,7,19\), every endpoint phase | \(103860/207360=577/1152\) |
| Same rows, 7 low digit zero, \(H\equiv1\pmod9\) | \(103993/207360\) |
| Same restriction, other endpoint phases | \(103860/207360\) |

The standalone 19-row can hit at most one \(c\bmod18\) for each \(d\), with conditional kill fraction \(19/20\). Its standalone optimum therefore kills \(19/360\). In contrast, the optimal shared 19-bin contains \(360/5535=8/123\) of the two-row mass, strictly above \(1/18\). As a disjoint-period control, replacing deterministic row 19 by 11 gives the exact product \((205/384)(1-(11/12)(3/25))=3649/7680\).

With **only outer row 11** added to \(3,7,19\), the table is multiplied exactly by \(1+4m_H/1111\), where \(m_H=2\) for \(H\bmod11\in\{1,3,4,5,9\}\) and \(m_H=3\) otherwise. The orders modulo 121 are 5 and 55, coprime to the common grid periods. Its \(5\times55\) orbit has \(11m_H\) hits modulo 11 and \(m_H\) hits modulo 121. Both factors occur on genuine growing phases. For example, take \(3^{990j+4}+5^{990j}\) and \(3^{990j+4}+5^{990j+4}\) for \(j\ge0\). This also gives a lower bound with the same error when additional arbitrary outer rows are present, since their normalized factors are at least one.

The coefficient is for the local survivor cost. It does not give a witness at a prescribed target. The separate integer control below has exact minimum shift \(82\), certified by explicit square coordinates and odd inert valuations on all 11 lower shifts.


## Replay

Run `python three95.py`. The finite recipe assumes fixed sets of special and outer rows. The exact leading coefficient is a normalized local survivor cost, not a true exception density or a prescribed-target representation result.
