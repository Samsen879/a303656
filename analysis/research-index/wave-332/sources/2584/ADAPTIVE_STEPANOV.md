# Adaptive Stepanov dimensions and an earlier exact L20 onset

The adaptive Stepanov bound pays for a strictly earlier whole-window onset. Both strict rational scalers passed at both points.

| Every real $X$ at or above | Physical ceiling | Safe ceiling |
|---|---:|---:|
| $2^{251\cdot2^{22}}$ | **7.3256942266275122%** | 7.3289409317385532% |
| $2^{2^{30}}$ | **7.2185380436419189%** | 7.2217498159058219% |

The bounds apply to the A303656 exception fraction in $(X,2X]$, with denominator $\lfloor2X\rfloor-\lfloor X\rfloor$. The earlier point reduces $\log_2 X_0$ by $20{,}971{,}520$ and beats the preceding physical ceiling of $7.3844963376365584\%$, which started at $2^{2^{30}}$. The tighter new ceiling applies from the original onset.

### Adaptive coset bound

Let $Z=2^{26}$, $H=27225$, $V=40H$, and $p>Z$. Write $a=\operatorname{ord}_p3$, $b=\operatorname{ord}_p5$, $h=[a,b]$, $n=\min(a,b)>10^4$, and $m=\max(a,b)$. Suppose $H\le h\le V$. For $r=a$ or $b$, let $u_r(C)$ count $x\in G_r$ with $x-1\in C$, where $C$ runs over nonzero multiplicative cosets of $G_h$. For every $k\ge1$, the sum of the $k$ largest occupancies is at most
$
F_r(k)=\min\!\left\{r,\ c_*(rh)^{1/3}k^{2/3}+\lambda\frac{rh}{p}k\right\},
\qquad c_*=\frac{493}{200},\qquad\lambda=\frac{200}{191}.
$

When the second branch is active, put $z=(rh/k)^{1/3}$. The useful change is to choose
$
A=\left\lfloor\tfrac45 z+rh/p\right\rfloor,\qquad
M=\left\lfloor\tfrac85 z\right\rfloor,\qquad B=\lfloor h/A\rfloor .
$
Here $z>\sqrt{c_*h}>250$, $A\ge199z/250$, $M\ge399z/250$, $A\le r$, $A/h<9/200$, and $M<p$. In particular $A>rh/p$.

Use the auxiliary polynomial with monomials $x^{i+rj}(x-1)^{h\ell}$, where $i<A$, $j<B$, and $0\le\ell<L$, with
$
L=1+\left\lfloor\frac{k(MA+M(M-1)/2)}{AB}\right\rfloor.
$
After clearing denominators in derivative order $d$, the constraints on a coset have degree at most $A-1+d$, so there are strictly fewer constraints than coefficients. In the first nonzero $\ell$-block the exponents are distinct and at most $A-1+r(B-1)\le rh/A<p$. Its $AB\le h$ monomials cannot vanish to order $h$ at 1, by the falling-factorial Vandermonde. This proves that the auxiliary polynomial is nonzero. Dividing its degree by $M$, the number of roots is at most
$
\frac{rh}{AM}+\frac{kh}{B}+\frac{kh(M-1)}{2AB}
<
c_*kz+\lambda k rh/p.
$
Indeed $h/B\le\lambda A$, and
$
\frac{1}{(199/250)(399/250)}+\frac85\lambda<c_*.
$

The exact collision identity is
$
\rho(p)=\frac1{ab}+\frac1{abh}\sum_C u_a(C)u_b(C).
$
Rearrangement and summation by parts bound the dot product by the dot product of the integer increments of $F_m,F_n$. Their derivatives are decreasing, so Chebyshev on each unit interval bounds that dot product by $\int F_m'F_n'$. The smaller profile saturates first. Writing $F_r=\min(r,U_r+\lambda rh\,t/p)$, the singular product integrates to at most $\frac43c_*^{3/2}m^{1/3}n^{2/3}\sqrt h$, by extending to the saturation point of $U_n$ alone. The affine terms cost at most $2\lambda mnh/p$, using the total mass $n$ of the smaller profile and $U_m\le m$ up to that stopping point. Consequently
$
\boxed{\displaystyle
\rho(p)\le\frac1{ab}+\frac{241}{1000}m^{-2/3}h^{-1/2}
+\frac{2\lambda}{p}.}
$
The existing $3/p$ row covers the affine term once. The argument uses both actual coset profiles on the same ambient group.

At the native omitted prime $p=67{,}400{,}639$, both orders are $821{,}959$. For $k=20$ the old sparse block has maximum exponent $259{,}741{,}629>p$. The adaptive block has maximum exponent $52{,}617{,}984<p$, and its occupancy bound is nontrivial. Exact enumeration gives 82 occupied cosets, maximum occupancy $10{,}214$, top-20 sum $202{,}698$, and squared sum $8{,}239{,}835{,}514$.

### Whole-window transfer

In the frozen tail, take the minimum of the old joint-order kernel and $(241/2407)h^{-1/2}$. Above $V$ this minimum equals the old $h^{-2/3}$ kernel, so the adaptive theorem is used only in its proved range. Recomputing the integral and the integer order-gap credit against the same new kernel gives the following directed ledger, in units of $10^{-24}$.

| Entry | Integer ticks |
|---|---:|
| Nonzero-displacement integral before credit | 272299321605990201 |
| Order-gap credit | 976914637920878 |
| Nonzero-displacement payment | 271322406968069323 |
| Complete omitted-tail payment | **303400698639514451** |

The base-3 anchor, mixed cofactors, retained-prime deep powers, full $Q,Q_I$, and original $3/p$ row are preserved. The signed scan at the earlier point uses its own literal prefix lengths. I withdrew the old projection-specific completion credit there. The rank coefficients can still be used because the original cumulative-mass certificate assigns each increment $\Delta M_j$ an upper rank $x_j$. For every new axis length $A$, the refund is bounded below by
$
\sum_j\Delta M_j\left(1/A-x_j/(4A^2)\right)_+
\ \ge\ M/A-T/(4A^2).
$
This keeps the earlier-point bound valid even when a rank used in the old certificate exceeds $4A$.

At $\ell=251\cdot2^{22}$, the directed full-$Q$ log guard has slack $60383529459/62500>900000$, and the AP guard has reserve $24832$. The charged low signed payments are $56744262141173$ and $36581425812560$ in units of $10^{-18}$. Both scalers retain the shifted physical endpoints $X-\sigma,2X-\sigma$. Their floor difference equals $\lfloor2X\rfloor-\lfloor X\rfloor$ for every integer label shift $\sigma$, with all original label multiplicities. The same conservative log-$Q$ allocation has negative slack at $250\cdot2^{22}$, so this certificate gives no lower onset there.


### Reproduce

Use the exact #2579 predecessor head 3950c4be33fc185ce0783dd4af8f604df910d729 and its exact transitive source pins. Run both `python3 -I -B a303656-stage-L20-ranked/replay_L20_adaptive_stepanov.py . full hex` and `python3 -I -B a303656-stage-L20-ranked/replay_L20_adaptive_stepanov.py . full hex early`. Both are strict whole-window exception caps, not a closure claim.
