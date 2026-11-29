# Count eighth lifts on the native index-7 rank-one branch

**All eleven rank-one parents on $(x,Z)=(5,4)$ reach $11^8$.** Each has $11^{16}$ seventh-layer roots, of which exactly $11^{12}$ extend. The eighth-layer count is **$11^{17}$ per parent and $11^{18}$ across the line**.

The new condition is a single affine equation on the two remaining leading free digits:
$
\boxed{w=4+s+5s^2+5v\pmod {11}.}
$
A separate check in the original equations shows that the previously exhibited seventh-layer root at $s=0$ has no eighth-layer child. Its raw row-29 carry is $4$.

### Exact coefficient carry

Set $p=11$. Use catalog index 7, twist $1$, gauge $x_1=1$, and $k=(1740,1722,1688,1362)$. The rank-27 original unit graph has free coordinates $27,\ldots,31$ and residual rows $14,15,28,29,30,31$, all zero-based. The free coordinates in the eleven parents have the form
$
y_{\rm free}+p(-95+20s,\,-10+2s,\,22+9s,\,s,\,0)+p^2h,
\qquad 0\le s<11.
$
The replay reconstructs $y$ from the pinned field seed. [Pinned original evaluator and catalog](https://github.com/Samsen879/a303656/tree/8efc05583b5128af699a9a5e2e4b63e417edf0ac/analysis/r11_seventh_native_rankzero)

On the previous branch, use these integer sections:
$
\begin{aligned}
z&=s^2+4+pa,\\
t&=-v-5(3z+7+5s+2s^2)+pb,\\
h&=(5(9+3s+8s^2)-t+4v-3w+5z+pd,\ t,\ v,\ w,\ z).
\end{aligned}
$
After solving the regular block, define the divided rows $G_{14}=F_{14}/p^4$, $G_{15}=F_{15}/p^5$, $G_{28}=F_{28}/p^6$, and $G_i=F_i/p^7$ for $i=29,30,31$. Their coefficient reductions mod $p$ satisfy
$
\begin{aligned}
G_{14}&=5+6s+6s^2+7s^3+(4+4s)v+10d,\\
G_{15}&=9+s+4s^2+8s^3+3s^4+(5+6s+8s^2)v+(3+2s)w+(2+9s)d+5b,\\
G_{28}&=5+9s+s^2+10s^3+8sv+(6+4s)w+4d+9b+2a,\\
G_{29}&=(2+s)G_{14}+5G_{15}+(10+6s)G_{28}+4+s+5s^2+5v-w,\\
G_{30}&=G_{31}=0.
\end{aligned}
$
The original residual has weighted degree at most seven mod $p^8$ on this section, with weights $(1,2,2,3,3,3)$ on $(s,v,w,a,b,d)$. The integral unit graph supplies this degree bound. The **94 lower Newton nodes** have unit factorials, so their raw divisibility and normalized comparisons certify these identities on the full branch.

The normalized equations $G_{14},G_{15},G_{28}$ have triangular Jacobian in $(d,b,a)$ over $\mathbf F_{11}$, with unit diagonal $10,5,2$. At level eight, solve these equations to precisions $p^4,p^3,p^2$, respectively. On that locus $G_{29}=0$ is exactly the boxed condition. For each $s$, $v,w$ run mod $p^6$, giving $p^{11}$ pairs after imposing the condition. The variables $a,b,d$ run mod $p^5$, with respectively two, three, and four digits determined by the triangular solves. This gives $p^{11+3+2+1}=p^{17}$ roots. Each extendible seventh-layer root has $p^5$ children by the original rank-27 Jacobian.

### Original-coordinate checks

The replay checks all 33 original equations and finds a genuine eighth-layer root in each parent. At $s=0$ it prints three matched controls:

| $v,w$ | Normal-digit choice | Sole failed original equation mod $p^8$ |
|---|---|---|
| $0,4$ | Solved | None |
| $0,5$ | Solved | $F_{29}=10p^7$ |
| $0,4$ | Next $a$-digit shifted by one | $F_{28}=2p^7$ |

The first and third controls have the same original residue mod $p^4$. In each negative control the failed original Jacobian row is zero mod $p$, so no top original digit can remove the obstruction.


Run `python3 -B index7_rank_one_eighth.py "$base/frozen"` with the pinned catalogue path linked above. The rank-zero line is not counted here.
