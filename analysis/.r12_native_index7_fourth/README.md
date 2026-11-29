# Count the literal native index-7 fourth-layer fibre

**Catalog index 7 has exactly $131\cdot11^{10}=3{,}397{,}802{,}622{,}731$ original-coordinate roots mod $11^4$ over the pinned field seed.** The three-dimensional translation space at level three shrinks to a common one-dimensional space for fourth-layer compatibility. The previously published $11^3$ witness has no child. Translating its leading parameter by one of the old kernel directions gives a branch with a verified $11^4$ child.

### Literal scope and carry contract

Set $p=11$. This calculation covers the entire fibre over catalog index 7, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The literal mod-$11$ seed, with zero-based coordinates, is

```text
(0,1,4,6,1,5,0,0, 5,8,8,9,8,4,0,0,
 3,7,1,10,10,9,0,0, 5,2,10,9,6,3,0,0)
```

The original rank-27 unit graph leaves coordinates $27,\ldots,31$ free and residual rows $14,15,28,29,30,31$. Let $y$ be its mod-$p^2$ base and $K$ its kernel frame, with identity on the five free coordinates. Then leading parameters $a$ specify literal parents $[y+pKa]_{p^2}$. [Pinned evaluator, catalog, and helper](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

On this graph the physical free shifts are $pa$. The normalized residual $Q=F_{\rm out}/p^2\bmod p$ has degree at most two and is recovered from **21 nodes**. Set
$
u=a_0+a_1-3a_4,\qquad
\ell=a_2+2a_3-5a_4-3u-7.
$
The coefficient identity is
$
Q=(3\ell^2+3u\ell,\;8\ell^2,\;0,\;0,\;0,\;0).
$
Thus the preceding zero locus is $\ell=0$, with translation frame
$
D_1=(10,1,0,0,0),\quad D_2=(0,0,9,1,0),\quad D_3=(3,0,5,0,1).
$

Parameterize this entire locus by
$
a(x,m,e,s)=(x,0,3x+7,0,0)
 +(m-3x+5+2s)D_1+sD_2+(e+2m)D_3.
$
The affine pullback of $Q$ vanishes coefficientwise. This allows a direct **35-node cubic packet** $C=F_{\rm out}/p^3\bmod p$ on this locus, using the original graph at precision $p^4$. The sufficient precision is the quadratic jet mod $p^3$ on the full graph and the cubic jet mod $p^4$ on this affine locus.

For a general next free digit $\eta$, the fourth-layer equation is
$
DQ(a)\eta=-C(x,m,e,s)\pmod p.
$
Its compatibility is tested in the cokernel of $DQ(a)$. On this chart the exact carry identities are
$
\begin{aligned}
C_{15}&=3e^2+4x^2e+6x^2m,\\
C_{28}&=e^2(8+3e+2m+x),\\
C_{29}&=8e^3,\qquad C_{30}=C_{31}=0,\\
C_{14}|_{x=0}&=e(2+9e+6m).
\end{aligned}
$
At $x=0$, the reduced Jacobian $DQ$ has rank zero. At $x\ne0$, its image is the original row-14 axis. Hence compatibility is exactly **$e=0$ and $xm=0$**.

The direction $2D_1+D_2$, corresponding to $s$, preserves compatibility on every quotient root. A shift by $D_3$ changes $e$, so the full old kernel fails to transport. There is also a distinction between raw and projected carry: at $(x,m,e)=(1,0,0)$, the raw row-14 carry is $4+8s^2$, while the projected carry is zero throughout the line.

### Exact multiplicities

Each compatible leading parent of reduced rank $d$ has $p^{5-d}$ possible first free digits and $p^5$ unrestricted top digits at level four.

| Stratum | Mod-$121$ parents reaching $11^4$ | Mod-$11^3$ points per such parent that extend | Mod-$11^4$ points per such parent |
|---|---:|---:|---:|
| $x=0,\ e=0$ | $p^2$ | $p^5$ | $p^{10}$ |
| $x\ne0,\ e=m=0$ | $(p-1)p$ | $p^4$ | $p^9$ |

Thus there are **231** compatible mod-$121$ parents. The full original counts through level four are $(1,p^5,p^9,p^{12}+(p-1)p^{10})$.

### Original-coordinate controls

The published mod-$11^3$ witness has leading parameter $a=(0,0,7,0,0)$. Direct forward differences from that literal point give zero original Jacobian row 14 and carry $4$. Translating the leading parameter by $D_3$ gives this original mod-$11^4$ child:

```text
(14333,1,12456,3526,9417,8475,11671,12441,13304,7488,1328,4794,14011,
 4514,5225,3927,4205,9687,7723,1033,670,9964,11374,1848,10972,11178,
 4344,42,6,135,0,11)
```

The replay also constructs two mod-$11^3$ points in the **same rank-one mod-$121$ parent**. One lifts. Changing one first free digit gives the other point, whose original row-14 carry is $2$ with zero original Jacobian row 14. These controls check both the failure across translated parents and the multiplicity within a compatible parent.


Use the pinned evaluator linked above and run `PYTHONPATH="$base" python -B index7_fourth.py "$base/frozen"`. Scope ends at level four for this one field seed.
