# Count eighth lifts on the native index-7 rank-zero m=7 line

**All eleven rank-zero $m=7$ parents from #412 reach $11^8$.** Exactly $11^{18}$ of the $11^{20}$ seventh-layer roots per parent extend. Each extendible root has $11^5$ children, giving **$11^{23}$ eighth-layer roots per parent and $11^{24}$ total**. The new conditions fix the next digits of $U,Z$ by two affine equations.

### Exact eighth-layer carry

Set $p=11$. Use catalog index 7, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The original unit graph has rank 27, free coordinates $27,\ldots,31$, and residual rows $14,15,28,29,30,31$, all zero-based. Its free coordinates have the form $y_{\rm free}+p\,a(s)+p^2h$, where
$
a(s)=(162+20s,\ 12+2s,\ 77+9s,\ s,\ 14),\qquad 0\le s<11.
$
The replay reconstructs the graph base $y$. [Seventh-layer result #412](https://github.com/Samsen879/a303656/pull/412) · [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

Keep $U=pA,\ Z=pB$ from level six. The seventh-layer conditions $L=M=0\bmod p$ give the integer sections
$
T=9(pV-10-10s-3s^2),\qquad
d=4\bigl(pR-(5+5s)W-(10+7s)T\bigr).
$
Define the shifted digits
$
\begin{aligned}
X&=A+8\bigl(6+4s+8s^2+s^3+(4+10s)W\bigr),\\
Y&=B+6\bigl(3+6s+2s^2+6s^3+(7+5s)W\bigr).
\end{aligned}
$
On this section, the normalized eighth-layer residual $C=F_{\rm out}/p^7\bmod p$ is
$
\begin{aligned}
C_{14}&=-(1+2s)X^2+(5+2s)XY+2Y^2+X(R+f)+Y(V+g),\\
C_{15}&=Y^2-2X^2,\qquad C_{28}=C_{29}=C_{30}=C_{31}=0,
\end{aligned}
$
where
$
\begin{aligned}
f&=-3W^2-2Ws^2+2Ws+2W+3s^4+5s^3-2s^2+4s+4,\\
g&=-5Ws-W-3s^3-4s^2+4s+4.
\end{aligned}
$
Since $2$ is a nonsquare mod 11, compatibility is exactly **$X=Y=0$**. On that locus the digits $R,V$ are free. Away from it their transport changes row 14 by $X\Delta R+Y\Delta V$.

**Precision and multiplicity.** The integer substitutions give weights $(1,3,3,2,4,3)$ on $(s,A,B,W,R,V)$. The integral unit graph has weighted degree at most eight mod $p^8$. The 101 lower Newton nodes have unit factorials, so their raw divisibilities and normalized comparisons certify the displayed identities coefficientwise. The $R,V$ slopes can also be read from the seventh-layer row 14: these shifts induce $\Delta L/p=\Delta R$ and $\Delta M/p=\Delta V\bmod p$, and the two old coefficients on $L=M=0$ are exactly $X,Y$.

At level eight $A,B,V$ run mod $p^5$, $W$ mod $p^6$, and $R$ mod $p^4$. The two affine conditions fix $A,B\bmod p$ for each $s,W$, leaving $p^{23}$ choices per parent. The regular graph gives one original point per choice. The original Jacobian has rank 27 in 32 coordinates, giving $p^5$ children per extendible point.

### Matched original-coordinate controls

All three controls share the same original residue mod $11^3$ in the $s=0$ parent.

| $(A,B,W,R,V)$ | $(C_{14},C_{15})$ | Reaches $11^8$ |
|---|---|---|
| $(7,4,0,8,0)$ | $(0,0)$ | Yes |
| $(8,4,0,8,0)$ | $(0,9)$ | No |
| $(7,4,0,9,1)$ | $(0,0)$ | Yes |

The negative has sole failed original equation $F_{15}=9p^7\bmod p^8$, and original Jacobian row 15 is zero mod $p$. The previously exhibited seventh-layer root also fails, with raw row-15 carry $6$. The replay prints the complete matched vectors and verifies an eighth-layer root in each of the eleven parents.


Run `python3 -B index7_m7_eighth.py "$base/frozen"` using the pinned catalogue. Together with #420 the exact pinned seed eighth-layer count is 11^24+11^18 across 22 parents. No level-nine inference.
