**All eleven catalog index-7 rank-zero $m=7$ parents reach $11^6$.** Each has $11^{14}$ roots mod $11^5$, of which exactly $11^{12}$ extend. Each extendible root has $11^5$ children, giving **$11^{17}$ roots per parent and $11^{18}$ across the line**.

The old three-dimensional translation space loses one direction on the sixth-layer solution set. A shift in that direction gives a same-parent obstruction in original row 15.

### Exact sixth-layer carry

Use $p=11$, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. In the original rank-27 unit graph, the five free coordinates are $27,\ldots,31$ and the residual rows are $14,15,28,29,30,31$, all zero-based. Write the free coordinates as $y_{\rm free}+p\,a(s)+p^2h$, where
$
a(s)=(162+20s,\ 12+2s,\ 77+9s,\ s,\ 14),\qquad 0\le s<11.
$
These are exactly the eleven $m=7$ parents. The replay reconstructs $y$ from the literal catalog seed. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

Parametrize $h$ using $u,v,w,t,e$ by
$
h=(u-v+3t,\ v,\ 6+7s+s^2+3u-2w+5t+e,\ w,\ t).
$
The fifth-layer condition is $e=0\bmod p$. Write $e=pd$ and use the following field coordinates:
$
U=u+\frac{5+3s+10s^2}{3},\qquad
Z=v+9w+5t+\frac{5+10s+8s^2+6u}{2},\qquad W=w,\quad T=t.
$
The exact residual after regular elimination, divided by $p^5$ and reduced mod $p$, is
$
\begin{aligned}
C_{14}={}&2Z^2+
  \bigl(10+10s+3s^2+(5+2s)U+5T\bigr)Z\\
 &+(10+9s)U^2+(10+7s)UT+(5+5s)UW+3Ud,\\
C_{15}={}&Z^2+9U^2,\\
C_{28}={}&C_{29}=C_{30}=C_{31}=0.
\end{aligned}
$
Since $-9=2\bmod 11$ is a nonsquare, row 15 vanishes exactly when $U=Z=0$. Row 14 then vanishes for every $W,T,d$.

**Precision and counting.** The original evaluator has coefficients integral at 11. The unit block gives a formal integral graph, so substitution at precision $p^6$ leaves a polynomial of weighted degree at most five in $(s,U,Z,W,T,d)$, with weights $(1,2,2,2,2,3)$. The integer sections for the displayed divisions use $4$ and $6$, the inverses of $3$ and $2$ mod 11. The 49 lower Newton nodes have unit factorials. Their raw divisibility by $p^5$ and agreement with the displayed carry certify the coefficient identity for all parameters. The replay also checks the fifth-layer entry condition on 35 nodes.

At level six, $U,Z,W,T$ run mod $p^4$ and $d$ runs mod $p^3$. The equations $U=Z=0\bmod p$ give $p^3p^3p^4p^4p^3=p^{17}$ points per parent, because the graph is bijective in the free coordinates. The original Jacobian has rank 27 throughout this field seed, giving $p^5$ children per extendible fifth-layer point.

### Translation and original-coordinate controls

The old translation group acts by shifting $(v,w,t)$ at fixed $s,u$. At level six its induced shift on row 15 is through $\Delta Z=\Delta v+9\Delta w+5\Delta t$.

- When $U\ne0$, the normal digit has image equal to the row-14 axis. The projected carry has translation kernel $\Delta Z=0$, of dimension two, and obstructs every point on that stratum.
- When $U=0$, the normal digit has zero image. The full carry polynomial is invariant under $\Delta Z=\Delta T=0$, a one-dimensional space. On the compatible plane $U=Z=0$, the solution set is preserved by the two-dimensional space $\Delta Z=0$.

In the same literal parent $s=0$, $h=(-6,8,12,0,0)$ has a genuine sixth-layer child. Shifting it by $(-1,1,0,0,0)$, the old $D_1$ direction mod 11, gives another genuine fifth-layer point whose **raw original row-15 carry is 1 and whose original Jacobian row 15 is zero**. The previously checked fifth-layer point with $h=(0,0,6,0,0)$ fails by the same original row. The new positive sixth-layer vector is
```text
(411257,1,1096506,1732286,1613503,1496588,211046,900416,
 1421480,1540195,1005298,378354,1000799,40451,1462164,1703724,
 858509,976367,629773,82092,1193609,49344,1621070,1258015,
 987684,141242,1050235,1065,1106,2302,0,154)
```



Run python3 -B index7_m7_sixth.py with the frozen catalog path from #401 as its argument.
