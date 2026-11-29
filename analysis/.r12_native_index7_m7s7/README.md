# Count seventh lifts on the native index-7 rank-zero m=7 line

**All eleven index-7 rank-zero $m=7$ parents reach $11^7$.** Exactly $11^{15}$ of the $11^{17}$ sixth-layer roots per parent extend. Each extendible root has $11^5$ children, giving **$11^{20}$ seventh-layer roots per parent and $11^{21}$ across the line**. Two new affine conditions govern the transition. The next digits of $U,Z$ are unrestricted once those conditions hold.

### Seventh-layer carry and precision

Set $p=11$. Use catalog index 7, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The original rank-27 graph has free coordinates $27,\ldots,31$ and residual rows $14,15,28,29,30,31$, all zero-based. The free coordinates are $y_{\rm free}+p\,a(s)+p^2h$, where
$
a(s)=(162+20s,\ 12+2s,\ 77+9s,\ s,\ 14),\qquad s\in\{0,\ldots,10\}.
$
The replay reconstructs the original graph base $y$. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

Keep the integer sections from level six:
$
\begin{aligned}
u&=U-4(5+3s+10s^2),\\
v&=Z-6(5+10s+8s^2+6u)-9W-5T,\\
h&=(u-v+3T,\ v,\ 6+7s+s^2+3u-2W+5T+pd,\ W,\ T).
\end{aligned}
$
The sixth-layer condition is $U=Z=0\bmod p$. Write $U=pA,\ Z=pB$ and define
$
L=(5+5s)W+(10+7s)T+3d,\qquad M=10+10s+3s^2+5T.
$
On this section, the seventh-layer residual $C=F_{\rm out}/p^6\bmod p$ is
$
\begin{aligned}
C_{14}&=L(A+\lambda)+M(B+\mu),\\
C_{15}&=7L^2+8M^2,\qquad C_{28}=C_{29}=C_{30}=C_{31}=0,
\end{aligned}
$
where
$
\begin{aligned}
\lambda&=4L+(10-s)M+(10+3s)W+4+10s+9s^2+8s^3,\\
\mu&=(5-4s)M+(9-3s)W+7+3s+s^2+3s^3.
\end{aligned}
$
Since $-8/7=2\bmod 11$ is a nonsquare, **compatibility is exactly $L=M=0$**. These conditions fix $T\bmod p$ and then $d\bmod p$ for each $s,W$. On the compatible locus every $A,B$ is allowed. Elsewhere their transport changes only row 14, by $L\Delta A+M\Delta B$.

**Reusable precision rule.** Let $P=F_{\rm out}/p^5$ on the sixth-layer chart, and let $\bar P$ be its coefficient reduction mod $p$. Because $P(0,0,W,T,d)$ is coefficientwise divisible by $p$, Taylor expansion in the two vanished variables gives
$
\frac{P(pA,pB,W,T,d)}p
\equiv
\frac{P(0,0,W,T,d)}p+
A\,\partial_U\bar P(0,0,W,T,d)+
B\,\partial_Z\bar P(0,0,W,T,d)\pmod p.
$
The old coefficient packet gives the two slopes $L,M$ in row 14 and zero slopes elsewhere. The new precision is needed only on $U=Z=0$. There the integral regular graph has weighted degree at most six mod $p^7$, with weights $(1,2,2,3)$ on $(s,W,T,d)$. The **39 lower Newton nodes** have unit factorials. Their raw divisibility and normalized comparisons certify the new base carry coefficientwise.

At level seven $A,B,d$ run mod $p^4$ and $W,T$ mod $p^5$. Fixing $T,d\bmod p$ leaves $p^{20}$ choices. The unit graph gives one original point per choice, and the original rank-27 Jacobian gives $p^5$ children per extendible sixth-layer root.

### Matched original controls

All four checked points below share the same original residue mod $11^3$, in the parent $s=0$. The replay checks the full original digit solve and prints the 32-coordinate positive and negative vectors.

| $(A,B,W,T,d)$ | $(C_{14},C_{15})$ | Reaches $11^7$ |
|---|---|---|
| $(3,0,0,9,3)$ | $(0,0)$ | Yes |
| $(4,1,0,9,3)$ | $(0,0)$ | Yes |
| $(3,0,0,9,7)$ | $(0,7)$ | No |
| $(4,0,0,9,7)$ | $(1,7)$ | No |

In the negative pair, original Jacobian row 15 is zero and its raw carry is $7$, so no top digit can fix it. The previously checked sixth-layer positive in this parent also fails at level seven, with raw row-15 carry $8$.


Run `python3 -B index7_m7_seventh.py "$base/frozen"` with the pinned catalogue path linked above. The rank-one line is not counted here.
