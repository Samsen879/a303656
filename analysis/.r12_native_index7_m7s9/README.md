# Count ninth lifts on the native index-7 rank-zero m=7 line

**All eleven rank-zero $m=7$ parents from #423 reach $11^9$.** Each has $12\cdot11^{25}$ ninth-layer roots, for **$12\cdot11^{26}$ total**. Exactly $12\cdot11^{20}$ of the $11^{23}$ eighth-layer roots per parent extend. The ninth-layer condition is a nonzero norm equation with twelve solutions, followed by a unit linear solve.

### Exact ninth-layer carry

Set $p=11$. Use catalog index 7, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The original rank-27 graph has free coordinates $27,\ldots,31$ and residual rows $14,15,28,29,30,31$, all zero-based. Its free coordinates are $y_{\rm free}+p\,a(s)+p^2h$, with $a(s)=(162+20s,12+2s,77+9s,s,14)$ for $0\le s<11$. The replay reconstructs $y,h$ using the same integer sections as #423. [Eighth-layer result #423](https://github.com/Samsen879/a303656/pull/423) · [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

Write the two vanished eighth-layer digits as $X=pI,\ Y=pJ$, using the exact integer shifts:
$
\begin{aligned}
A&=pI-8\bigl(6+4s+8s^2+s^3+(4+10s)W\bigr),\\
B&=pJ-6\bigl(3+6s+2s^2+6s^3+(7+5s)W\bigr).
\end{aligned}
$
Keep the eighth-layer parameters $R,V,W$. With the functions $f,g$ from #423, put $r=R+f(s,W)$ and $z=V+g(s,W)$. The new coefficient identities for $C=F_{\rm out}/p^8\bmod p$ are
$
\begin{aligned}
C_{14}&=r(I+\alpha)+z(J+\beta)+4r^2-(s+1)rz+(5-4s)z^2+s+5,\\
C_{15}&=7r^2+8z^2-1,\qquad C_{28}=C_{29}=C_{30}=C_{31}=0,
\end{aligned}
$
where
$
\begin{aligned}
\alpha&=-4W^2+2Ws^2-4Ws-3W+s^4+2s^3-5s^2+5s+4,\\
\beta&=4W^2-2Ws^2-3Ws-2W+2s^4+2s^3+5s^2+2s+4.
\end{aligned}
$

The norm equation $7r^2+8z^2=1$ has 12 ordered pairs over $\mathbf F_{11}$, all with $r\ne0$. Thus for each $s,W$ and each norm pair, every $J\bmod p$ gives a unique $I\bmod p$.

**Precision and weights.** The integer sections give weights $(1,2,4,4,4,3)$ on $(s,W,I,J,R,V)$. The integral unit graph has weighted degree at most eight mod $p^9$. The **80 lower Newton nodes** have unit factorials, so raw divisibility by $p^8$ and the normalized comparisons certify the displayed identities coefficientwise. At level nine, $W,V,I,J,R$ run mod $p^7,p^6,p^5,p^5,p^5$, respectively. The norm pair fixes the leading digits of $R,V$, and the row-14 solve fixes the leading digit of $I$. This leaves $12p^{28-3}$ points per parent. Each extendible eighth-layer root has $p^5$ children by the original rank-27 Jacobian.

### Matched original-coordinate controls

In the $s=0$ parent, all three controls share their original residue mod $11^4$.

| $(W,I,J,R,V)$ | Raw $(F_{14}/p^8,F_{15}/p^8)\bmod p$ | Reaches $11^9$ |
|---|---|---|
| $(0,4,0,9,10)$ | $(0,0)$ | Yes |
| $(0,3,0,10,10)$ | $(0,2)$ | No |
| $(0,5,0,9,10)$ | $(2,0)$ | No |

Each negative has a single failed original equation. Original Jacobian rows 14 and 15 are zero mod $p$, so no top digit can remove either carry. The replay checks all 33 original equations, prints the complete matched vectors, and verifies a ninth-layer root in each of the eleven parents. It also checks that the previously exhibited eighth-layer root has raw row-15 carry $2$.


Run `python3 -B index7_m7_ninth.py "$base/frozen"` using the pinned catalogue. Together with #426 the pinned whole seed has 12*11^26+11^18 ninth-layer roots across 12 literal parents. No subsequent claim.
