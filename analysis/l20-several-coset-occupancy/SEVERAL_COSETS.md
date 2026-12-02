# A several-coset occupancy polynomial and the exact L20 ledger

The several-coset bound lowers the frozen physical whole-window ceiling to **$7.3844963376365584\%$**, a drop of **$0.5295919400718455$ percentage points**. The safe ceiling is **$7.3877081099004615\%$**. Both strict replays passed at the original onset $X\ge2^{2^{30}}$.

| Exact ledger item | Cyclotomic cofactor baseline | Several-coset bound |
|---|---:|---:|
| Nonzero-displacement payment, $10^{-24}$ units | 373690882056949487 | **295480927186975730** |
| Complete omitted-tail payment, $10^{-24}$ units | 405769173728394615 | **327559218858420858** |
| High-conductor window payment, $10^{-18}$ units | 33246170326177870 | **27950250925459416** |
| Safe numerator, denominator $10^{18}$ | 79173000499723070 | **73877081099004615** |
| Physical numerator, denominator $10^{18}$ | 79140882777084039 | **73844963376365584** |

Full $Q,Q_I$, the 707-prime panel, the cyclotomic cofactor bound, and the remaining tail payments retain their frozen values. The conclusion uses the two physical endpoints $X-\sigma,2X-\sigma$, the same label multiplicities, and the integer denominator $\lfloor2X\rfloor-\lfloor X\rfloor$.

### Bound several cosets with one polynomial

Let the two multiplicative subgroups have sizes $a,b$, put $h=[a,b]$, and write $m=\max(a,b)$, $n=\min(a,b)$. Set $H=27225$, $U=7H=190575$, and $C=487/200$. In the range
$
p>2^{26},\qquad H\le h\le U,\qquad n>10000,
$
the sum of the $k$ largest coset occupancies for either subgroup of size $r\in\{a,b\}$ is at most
$
F_r(k)=\min\{r,\ C(rh)^{1/3}k^{2/3}\}.
\tag{1}
$
The occupancy in an ambient coset $D$ counts $x$ in the subgroup with $x-1\in D$.

Only the case $C(rh)^{1/3}k^{2/3}<r$ needs a polynomial. Put $z=(rh/k)^{1/3}$ and choose
$
A=\lfloor4z/5\rfloor,\qquad M=\lfloor8z/5\rfloor,\qquad B=\lfloor h/A\rfloor.
$
Use monomials $x^{i+rj}(x-1)^{h\ell}$ for $0\le i<A,\ 0\le j<B,\ 0\le\ell<L$, where
$
L=1+\left\lfloor\frac{k[MA+M(M-1)/2]}{AB}\right\rfloor.
$
For each chosen coset and $0\le t<M$, multiply the $t$-th derivative by $x^t(x-1)^t$, then substitute $x^r=1$ and the fixed coset value of $(x-1)^h$. The resulting polynomial has degree at most $A-1+t$. Vanishing on all $k$ cosets therefore costs at most $k[MA+M(M-1)/2]$ linear constraints, strictly fewer than the coefficient count.

The resulting polynomial is nonzero. Its first nonzero block in powers of $(x-1)^h$ has at most $AB\le h$ distinct monomials of degrees below $p$. The falling-factorial Vandermonde at $x=1$ prevents that block from having multiplicity $h$. The degree check follows from the nontrivial-case inequality
$
k<\frac{r}{C^{3/2}\sqrt h}.
$
It gives $z>\sqrt C\sqrt h>250$ and
$
A-1+r(B-1)
\le rh/A
<\frac{r\sqrt h}{(199/250)\sqrt C}<p.
$
Also $M<p$ and $A/h<2/75$. The chosen cosets are disjoint, so counting all their roots with multiplicity $M$ gives the bound
$
kz\left[\frac1{(199/250)(399/250)}+\frac{8/5}{1-2/75}\right]
<Ckz.
$
This proves (1) with explicit rational guards.

### Product of the two actual profiles

Sort each occupancy profile decreasingly. Rearrangement bounds the actual dot product by the sorted dot product. By (1), each sorted profile is weakly majorized by the increments of $F_r$. Applying Abel summation to each side, then using the common decreasing direction of the two derivatives on every unit interval, gives
$
\sum_D n_a(D)n_b(D)
\le \int_0^\infty F_m'(t)F_n'(t)\,dt
=\frac43 C^{3/2}m^{1/3}n^{2/3}\sqrt h .
$
The **smaller** profile runs out of mass first, at $t=n/(C^{3/2}\sqrt h)$. This is the additional information supplied by the product bound.

Dividing by $abh$ in the exact coset collision formula yields
$
\rho(p)-\frac1{ab}
\le \frac43 C^{3/2}m^{-2/3}n^{-1/3}h^{-1/2}
<\frac6{25}m^{-2/3}h^{-1/2}.
\tag{2}
$
The calculation retains the two actual profiles on the same ambient cosets. The mixed-cofactor sum continues to use the original base-3 anchor.

A native control in the improved branch is $p=72737089$, with $(a,b,h)=(77052,38526,77052)$. Exact modular enumeration gives 944 occupied cosets on each axis, largest occupancies 126 and 72, and actual dot product **3212667**. The sorted dot product is **3247762**.

### Transfer and replay

Below $U$, use the decreasing upper envelope
$
W(h)=\max\!\left\{\frac{240}{2407}h^{-1/2},\,U^{-2/3}\right\}.
$
Above $U$, use $W(h)=h^{-2/3}$. This joins at $U$ and keeps the frozen factor $2407/1000$ outside the integral. I recomputed both the directed integral and the $h/m$ gap credit using this same $W$. The directed upper payment before credit is `296393318913945052`, and the rounded-down credit is `912391726969322`, both in $10^{-24}$ units.



### Replay

Use exact #2571 head 587770ed33e91444e50910330107d05d0123a66a and all of its byte-pinned transitive antecedents, in the original frozen relative paths. Run `python3 -I -B a303656-stage-L20-ranked/replay_L20_several_cosets.py . full hex`. This is a density bound from the same onset, not a global conjecture proof.
