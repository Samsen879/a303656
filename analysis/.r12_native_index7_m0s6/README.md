# Close the native index-7 rank-zero m=0 line at level six

**All eleven catalog index-7 rank-zero $m=0$ parents first fail at $11^6$.** Each has $11^{13}$ genuine roots mod $11^5$. Every integer representative $x$ of any of those roots satisfies the same obstruction in the original equations, with zero-based row numbers:
$
\boxed{F_{28}(x)-7F_{15}(x)\equiv 2\cdot11^5\pmod{11^6}.}
$
Thus none of the $11^{14}$ fifth-layer roots on this line has a sixth-layer child.

### Normalized carry

Set $p=11$. Use the pinned index-7 field seed, twist $1$, $k=(1740,1722,1688,1362)$, and gauge $x_1=1$. The original rank-27 unit graph has free coordinates $27,\ldots,31$ and remaining original rows $14,15,28,29,30,31$. Let $y$ be the base obtained by the original digit solve with the first available pivots and zero free correction. The eleven parents are specified by free coordinates $y_{\rm free}+p\,a(s)\bmod p^2$, where
$
a(s)=(50+20s,\ 5+2s,\ 7+9s,\ s,\ 0),\qquad 0\le s<11.
$
The regular unit block determines all other coordinates of each parent. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

For free coordinates $y_{\rm free}+p\,a(s)+p^2h$, use the invertible affine parametrization
$
h=(u-t-2w-3z,\ t+2w+6z,\ 4+3s+s^2+3u-2w+5z+e,\ w,\ z).
$
At level five, row 15 divided by $p^4$ is $8e^2$ mod $p$. On $e=0\bmod p$, row 14 divided by $p^4$ is $10u+7t+1+4s+6s^2$. The other four rows vanish. Therefore the full fifth-layer locus is parametrized using the integer sections
$
e=pb,\qquad t=-8(10u+1+4s+6s^2)+pd.
$

Write $C=F_{\rm out}/p^5\bmod p$ on this graph. The sixth-layer identities are
$
\begin{aligned}
C_{15}&=7+5s^2+6z, & C_{28}&=7+2s^2+9z,\\
C_{29}&=C_{30}=C_{31}=0, &
C_{14}&=R(s,u,w,z)+(1+4s+10s^2+3u)b+7d .
\end{aligned}
$
The replay includes the explicit polynomial $R$. The $d$-pivot removes row 14. The remaining pair satisfies $C_{28}-7C_{15}=2$ identically. Both original Jacobian rows 15 and 28 are zero at the pinned field seed, so their sixth-layer carries are invariant under every change of the top original digit. This transfers the identity from the graph to every representative of every genuine fifth-layer root.

**Why the coefficient check is exhaustive.** The unit block defines an integral formal graph, centered at its regular Hensel lift with the base free coordinates fixed. After the integer substitutions above, each parameter of weight $j$ enters the free shifts with divisibility at least $p^j$. At precision $p^6$ only weighted degree at most five survives, with weights $(1,2,2,2,3,3)$ on $(s,u,w,z,b,d)$. The 42 lower Newton nodes have unit factorials. Their raw divisibility by $p^5$ certifies coefficient divisibility, and agreement after division certifies the displayed identities. The fifth-layer check uses 35 nodes by the same argument.

### Original-coordinate controls and multiplicity

The replay constructs two controls in **each** of the eleven parents. One satisfies every original equation mod $11^6$ except row 28, which has carry $2$. The other satisfies every original equation mod $11^6$ except row 15, which has carry $6$. Thus both rows are essential for this exclusion even with all other original equations imposed. The controls reduce to distinct genuine mod-$11^5$ roots in the same parent.

For the fifth-layer count, $u,w,z$ run mod $p^3$ and $b,d$ mod $p^2$, giving $p^{13}$ per parent. At level six those moduli become $p^4$ and $p^3$. If either obstructing row is omitted at level six while the full level-five condition is required, the other row fixes $z\bmod p$ and row 14 fixes $d\bmod p$. This gives exactly $p^{16}$ sixth-layer representatives per parent for either omission.


Run `python3 -B index7_m0_sixth.py "$base/frozen"` with the pinned catalogue path from [#401](https://github.com/Samsen879/a303656/pull/401). This is only the m=0 rank-zero line.
