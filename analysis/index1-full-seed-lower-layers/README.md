# Exact low-precision classification of the full native index-1 seed

**The catalog index-1 seed has \(161{,}051\) genuine mod-\(121\) heads. Exactly \(14{,}641\) reach \(11^3\), and exactly \(231\) reach \(11^4\).** The fourth-capable heads split into 110 rank-one heads and a 121-head rank-zero plane. On that plane, exactly 22 heads reach \(11^5\). The previously closed \(h_2\) belongs to an eleven-head family with an explicit original-coordinate graph bijection through \(11^5\).

### Third and fourth layers

Set \(p=11\). Use catalog index 1, twist \(1\), gauge \(x_2=1\), and zero-based indices. The 27-row unit minor leaves free coordinates \(h=(x_{27},\ldots,x_{31})\) and original residual rows \(14,15,28,29,30,31\). Let
\[
\begin{gathered}
h_2=(114,0,41,33,44),\qquad h=h_2+p\tau,\\
\tau=(X,Y,0,0,0)+rK+sE+tW,\\
K=(2,7,1,0,0),\quad E=(7,4,0,1,0),\quad W=(1,1,0,0,1).
\end{gathered}
\]
The five displayed directions form a basis. Each digit choice therefore specifies a distinct mod-\(121\) head on the original graph.

| Capability | Condition on the five digits | Heads | Roots at that layer per head |
|---|---|---:|---:|
| Modulo \(11^2\) | All choices | \(11^5\) | \(1\) |
| Reaches \(11^3\) | \(Y=2X\) | \(11^4\) | \(11^5\) |
| Reaches \(11^4\), rank one | \(Y=2X,\ X\ne0,\ r+7t=-X,\ t=7\) | \(110\) | \(11^9\) |
| Reaches \(11^4\), rank zero | \(X=Y=0,\ r+7t=0\) | \(121\) | \(11^{10}\) |

The rank is that of the divided third-layer head Jacobian. To see the carry, put \(L=Y-2X\) and \(\zeta=X+r+7t\). All six graph residuals vanish modulo \(p^2\). The leading two heads after division by \(p^2\) are \(L(3X+10L)\) and \(2L^2\). The four other rows already vanish modulo \(p^3\). Thus \(L=0\) is exactly the third-layer gate.

On the literal section \(Y=2X\), row 29 divided by \(p^3\) is \(\zeta^3\bmod p\). It is unchanged by any next digit. On \(\zeta=0\), the actual next carry in rows \(14,15,28,29,30,31\) is
\[
\bigl(A,\ X^2(7-t),\ 0,0,0,0\bigr),
\]
where
\[
A=X(4X^2+2Xs+2Xt-4X-2s^2+2st+3s-5t^2-4t+5).
\]
The next \(Y\)-digit changes row 14 by \(3X\) times that digit and leaves the other five carries fixed. This gives both rank strata and their weights in the table. The replay verifies these coefficient identities from 56 evaluations of the original graph modulo \(p^4\).

### The family containing \(h_2\)

Write the rank-zero heads as \(h_2+p(aD+bE)\), with \(D=K+3W=(5,10,1,0,3)\). For arbitrary higher free digits in those heads, the fifth-layer tail packet is
\[
(F_{28},F_{29},F_{30},F_{31})/p^4
\equiv \bigl(2a^3(a-6),0,0,0\bigr)\pmod p.
\]
It leaves exactly the two lines \(a=0\) and \(a=6\).

On \(a=0\), set \(h=h_2+pbE+p^2u\) and use \((X,Y,r,s,t)\) as the coordinates of \(u\) in the same basis. Put
\[
\alpha_b=9+6b+3b^2,\qquad \beta_b=9+3b^2,\qquad
\ell=(Y-\beta_b)-2(X-\alpha_b).
\]
The two divided fifth heads are precisely
\[
\bigl(\ell(3(X-\alpha_b)+10\ell),\ 2\ell^2\bigr).
\]
The shifts \((X,Y)\mapsto(X+\alpha_b-9,Y+\beta_b-9)\), followed by restoring the regular graph coordinates, give a bijection from the \(h_2\) roots to those of each \(a=0\) head through \(p^5\). Each has \(p^{14}\) fifth-layer roots.

On \(a=6\), row 15 is again a square, \(2(Y-2X-5-9b-8b^2)^2\), and the remaining head has slope \(-5\) along \(K\). Each of these eleven heads also has \(p^{14}\) fifth-layer roots. Its fifth-layer divided Jacobian has rank one throughout the zero locus. The \(a=0\) locus also contains a rank-zero slice. The packet equivalence proved here is for \(a=0\) through \(p^5\). The later closure of \(h_2\) and the fifth-layer status of the 110 rank-one heads are outside this calculation.

### Native controls and replay

Two new genuine fifth-layer roots have mod-\(121\) free heads `(70,44,41,44,44)` on \(a=0,b=1\) and `(37,99,107,44,0)` on \(a=6,b=1\). The rank-zero head `(48,110,52,33,77)` on \(a=1,b=0\) gives a genuine fourth-layer root with row-28 carry \(1\) and an inconsistent full 33-row next-digit system. The replay prints complete original coordinates and also checks positive and negative controls at the earlier transitions.

Run `python3 -B verify.py FROZEN_DIR`. I ran the check against the local frozen source files. [Pinned evaluator and catalog](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient)
