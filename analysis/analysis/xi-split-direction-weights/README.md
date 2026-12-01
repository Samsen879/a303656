# Expand the exact Xi square-trace chart by splitting Gaussian direction weight

Correctly distinguishes #1871's original placement from a larger chart where both 5² and 37² may be allocated separately. Reconstructs two actual integer norm pairs from an ordinary-height literal square trace missing the 3-head; a genuine changed exponent passes both heads and six inert controls but no Fano marks. All nine weights still require a proper literal residual split. Root replay passed.

A split \(5^2/37^2\) trace **can give both genuine integer norms at the same \(U\)**. The previous sign test correctly rejected it for the placement that puts all of \(185^2\) on one side. Splitting the Gaussian direction coefficient between the two sides removes that restriction.

For the literal \(\Xi\), I replayed the previously rejected square trace and obtained both original integer coordinate pairs at ordinary height. It passes the dyadic head and all six inert reads, but fails the \(3\)-head. A changed-exponent control with the **same primitive residual blocks** passes both heads and all six inert reads at ordinary height. Neither control passes a complete Fano row. No new literal factor or sixth row was found.

### Exact bridge from a square trace to coordinates

Write \(\Xi=\bar g f\), \(R=N(\Xi)\), and \(h=185^2\). Suppose \(U>0\) and
\[
 U^2-hR=v^2.
\]
Set \(A=U-v,\ B=U+v,\ a=\gcd(A,h)\), and \(D=A/a\). Since \(AB=hR\) and \(\gcd(h,R)=1\), we get
\[
 D\mid R,\qquad 2U=aD+(h/a)(R/D).
\]
The Gaussian gcd with the primitive part of \(\Xi\) recovers \(g,f\) with \(N(g)=D\). The only inert prime in \(R\) is \(3\). Its exponent in \(D\) must be even for this recovery, which the unit \(3\)-head guarantees by placing the whole \(3\)-part on one side.

For each original direction \(K_\pm=\pm153+104i\), choose
\[
 K_\pm=A_\pm\overline{B_\pm},
 \qquad N(A_\pm)=a,\quad N(B_\pm)=h/a.
\]
These factors exist for every \(a\mid h\), since \(K_\pm\) is primitive and its norm is \(h\). Now put \(P_\pm=A_\pm g\) and \(Q_\pm=B_\pm f\). The cross term is unchanged:
\[
 P_\pm\overline{Q_\pm}=K_\pm\bar\Xi .
\]
Its real part is \(-b^2\) for \(K_-\) and \(c^2\) for \(K_+\). Also \(N(P_\pm)+N(Q_\pm)=2U\). Hence
\[
 \frac{P_\pm^2-Q_\pm^2}{2}
\]
gives the two required Gaussian coordinates. Both squares are \(1\bmod2\) because their norms are odd, so the coordinates are integral. Thus, under the unit \(3\)-head, **the square-discriminant test is exact for this enlarged fixed-\(\Xi\) construction**.

The bridge preserves the existing search arithmetic. At every physical \(p^2\), the original \(D\) menu becomes the new menu by scaling residues by \(h/a\), including the forbidden lifts. For height, with \(V=\lfloor\sqrt{2b^4+25}\rfloor\) and \(J=\lfloor\sqrt{V^2-hR}\rfloor\), the exact window is \(V-J\le aD\le V+J\). The old mod-11 nonsquare veto still applies because \(hR\) is unchanged.

There is still a genuine divisor obstacle. For the literal exponent, allowing all nine weights \(a\mid h\) cannot reach ordinary height with a unit \(3\)-head if each of \(C_1,C_2\) is allocated whole. The replay proves this by bounding those products on either side of the height interval. At least one proper residual split is still needed.

### Standalone replay

Run `python3 -I -B check.py` in this directory.

```text
paired height control 11305 25 146411 0 27 () (7, 11, 19, 23, 31, 101399)
paired height control 1 25 110579 2 27 () (7, 11, 19, 23, 31, 101399)
all nine weights require a proper residual split
```
