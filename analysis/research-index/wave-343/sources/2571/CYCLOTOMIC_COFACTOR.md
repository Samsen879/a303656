# Cyclotomic cofactor filtration at each actual anchor order

The cyclotomic cofactor filtration lowers the frozen physical whole-window ceiling to **$7.9140882777084039\%$**, a drop of **$0.3163240766353564$ percentage points**. The safe ceiling is **$7.9173000499723070\%$**. Both strict replays passed at the original onset $X\ge 2^{2^{30}}$.

| Exact ledger item | Cofactor exclusion baseline | Cyclotomic filtration |
|---|---:|---:|
| Nonzero-displacement payment, $10^{-24}$ units | 421094749234981929 | **373690882056949487** |
| Complete omitted-tail payment, $10^{-24}$ units | 453173040906427057 | **405769173728394615** |
| High-conductor window payment, $10^{-18}$ units | 36409411092531434 | **33246170326177870** |
| Safe numerator, denominator $10^{18}$ | 82336241266076633 | **79173000499723070** |
| Physical numerator, denominator $10^{18}$ | 82304123543437603 | **79140882777084039** |

The 707-prime panel, full $Q,Q_I$, mixed-cofactor and high-power coverage, and signed payments retain their frozen values. So do the head, the two actual endpoints $X-\sigma,2X-\sigma$ with their label multiplicities, and the integer denominator $\lfloor2X\rfloor-\lfloor X\rfloor$.

### Actual-order filtration

Write $a=\operatorname{ord}_p3$, $H=27225$, and let
$
r_a(d)=\frac{\operatorname{ord}_d3}{\gcd(a,\operatorname{ord}_d3)},\qquad
F_a(j)=\sum_{\substack{(d,P_0)=1\\r_a(d)\le j}}\frac1d .
$
The companion factor is $\sum_{j\ge1}F_a(j)/[j(j+1)]$. A companion in layer $j$ divides $(3^a)^i-1$ for some integer $i\le j$. Consequently its enclosing lcm divides
$
\prod_{n\le j}\Phi_n(3^a).
$
This gives a layer-dependent logarithmic budget. In fact $\log\Phi_n(3^a)\le a\varphi(n)\log3+1$, by the explicit product formula for $\Phi_n$ and the bound $\sum_{k\ge1}-\log(1-3^{-ak})<1$.

Use $D=(7/10)\cdot34215$ for the log budget of $P_0$ and the entire frozen panel, and set
$
L_j=\tfrac{1099}{1000}\sum_{n\le j}\varphi(n)+j/H,\qquad
w_j=\frac1{j(j+1)}.
$
The enclosing integer, after adding $P_0$ and the excluded panel primes, has log at most $aL_j+D$ and greater than $a$. The same totient bound and Euler divisor as before therefore give
$
F_a(j)\le \frac{891}{3700}
 D_j(a)\left[\log(aL_j+D)+\frac{251}{1782}\right].
$
Here $D_j(a)$ is the frozen excluded-prime product for $j\le12$, and $D_j(a)=1$ for $j>12$. The bracket exceeds 10, so the old simultaneous panel saving of $2.155$ still applies throughout $H<a\le2^{19}$. [Frozen cofactor ledger]

Concavity of $\log$ compresses the new layer budget into one increasing function of the **actual anchor**:
$
\sum_jw_j\log(aL_j+D)
\le \log\left(a+D\sum_j\frac{w_j}{L_j}\right)+\sum_jw_j\log L_j .
$
The first 256 totient sums are exact. For the remaining layers, $1/L_j\le1$, $L_j<(11/10)j^2$, and $\sum_{j\ge257}w_j\log j\le(\log257+1)/257$. The directed constants round upward to $13625$ and $1.370$, including the totient remainder. Thus the transferable bound is
$
\boxed{\displaystyle C(a)\le \frac{891}{3700}
 \left[\log(a+13625)+1.370-2.155\,1_{a\le2^{19}}\right]\qquad(a>H).}
$
All companion layers and prime powers are covered. The panel size is unchanged.

### Cutoff and orientation audit

For the prime-local nonzero-displacement term, the exact coset sum is
$
\rho(p)-\frac1{ab}
=\frac1{abh}\sum_C n_A(C)n_B(C),
\qquad h=[a,b].
$
Use the maximum intersection bound on the subgroup of size $m=\max(a,b)$ and sum the other profile. Its total is $\min(a,b)-1$, so the contribution is at most the maximum intersection bound divided by $mh$. This works in either local orientation. The companion argument in the replay still uses the literal base-3 anchor $a$. [Exact coset formula and local orientation]

For the previous cutoff, write $G(x)=(\log x+3)/x^{2/3}$. The maximum of $G(M)$ and the discounted expression below $M=2^{19}$ is decreasing, and it joins $G$ at $M$. Charging the credit only for $m\le M$ is valid because $a\le m$. The new replay uses the same construction with $K(x)=\log(x+13625)+1.370$ in the numerator. In particular, $K(a)\le K(m)$, and $xK'(x)\le1$ proves that both the plain and discounted kernels decrease. The order-gap credit is recomputed with this envelope. Its divisibility step $h/m\in\mathbb N$ is valid whichever axis supplies $m$.

Two exact omitted-prime controls exercise the cutoff on the $m=b$ side.

| $p$ | $a$ | $b=m$ | $h$ | Panel credit in the envelope |
|---:|---:|---:|---:|---|
| 67630081 | 211344 | 301920 | 2113440 | Applied |
| 67109123 | 193957 | 67109122 | 67109122 | Full outer branch |

A separate swapped companion estimate is also valid. For $d=5^e d_0$, $5\nmid d_0$, use the stabilized base-5 orbit. Its read is zero modulo $5^e$ and a unit orbit modulo $d_0$. Conditioning on its anchor phase gives the quotient $\operatorname{ord}_{d_0}5/\gcd(b,\operatorname{ord}_{d_0}5)$. Summing the $5^e$ weights gives $5/4$, which cancels the extra $5/4$ in the Euler divisor for $5P_0$. The enclosing lcm has log below $4.1bj^2$ for $b>10000$, giving $C_5(b)\le(891/3700)(\log b+3.6)$. This optional bound is for the complete-cycle tail. The replay uses the sharper base-3 filtration above.



### Replay

Use the exact antecedents of #2565, head 51be68500087ab286989bbe6ce79082b4171fc79, with the original relative locations and byte pins. Execute `python3 -I -B a303656-stage-L20-ranked/replay_L20_cyclotomic_cofactor.py . full hex`. The window denominators and both original physical endpoints are unchanged.
