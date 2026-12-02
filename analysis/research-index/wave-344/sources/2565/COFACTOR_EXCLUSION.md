# Anchor-conditioned cofactor exclusions in the exact L20 ledger

An anchor-conditioned cofactor bound lowers the frozen physical whole-window ceiling to **$8.2304123543437603\%$**, a drop of **$0.5258090979279647$ percentage points** from the weighted-hexagon result. The safe ceiling is **$8.2336241266076633\%$**. Both strict replays passed at the original onset $X\ge2^{2^{30}}$.

| Exact ledger item | Weighted hexagon | With cofactor exclusions |
|---|---:|---:|
| Nonzero-displacement payment, $10^{-24}$ units | 500826680021278284 | **421094749234981929** |
| Complete omitted-tail payment, $10^{-24}$ units | 532904971692723412 | **453173040906427057** |
| High-conductor whole-window payment, $10^{-18}$ units | 41667502071811081 | **36409411092531434** |
| Safe whole-window numerator, denominator $10^{18}$ | 87594332245356281 | **82336241266076633** |
| Physical whole-window numerator, denominator $10^{18}$ | 87562214522717250 | **82304123543437603** |

The hexagon capacity, original head, full $Q,Q_I$, signed tail, and other complete-tail terms retain their frozen values. The proof covers every real $X$ in the original range, with both physical endpoints $X-\sigma,2X-\sigma$, original label multiplicities, and integer denominator $\lfloor2X\rfloor-\lfloor X\rfloor$.

### Cofactor exclusion bound

Let $a=\operatorname{ord}_p3$ be the actual omitted-prime anchor. For a companion $d$ coprime to $P_0$, put
$
r_a(d)=\frac{\operatorname{ord}_d3}{\gcd(a,\operatorname{ord}_d3)}.
$
The frozen collision argument pays this companion by $1/r_a(d)$. It fixes the three other full exponent addresses and the remaining exponent modulo $a$. The remaining read lies in a coset of size $r_a(d)$ and has at most one valid value. Thus the complete cofactor factor is
$
C(a)=\sum_{(d,P_0)=1}\frac1{d\,r_a(d)}
=\sum_{j\ge1}\frac{F_a(j)}{j(j+1)},
\qquad
F_a(j)=\sum_{\substack{(d,P_0)=1\\r_a(d)\le j}}\frac1d .
$

Take the 707 primes $q\le12000$ with $q\equiv1\bmod4$. If
$
\frac{\operatorname{ord}_q3}{\gcd(a,\operatorname{ord}_q3)}>j,
$
then $q$ and all its positive powers are absent from every companion counted by $F_a(j)$. Indeed, $q\mid d$ implies $\operatorname{ord}_q3\mid\operatorname{ord}_d3$, and the corresponding quotients after removing the part shared with $a$ preserve divisibility. Write $D_j(a)$ for the product of $1-1/q$ over these excluded panel primes.

Every admitted $d$ divides one of $3^a-1,\ldots,3^{aj}-1$. Enlarge their lcm by $P_0$ and the excluded panel primes. The enlarged integer $n$ still satisfies
$
a<\log n<2aj^2.
$
The lower bound follows from $3^a-1\mid n$. For the upper bound, the product of $P_0$ and the entire panel has bit length 34215, and
$
1.099+\frac{0.7\cdot34215}{27225}<2.
$
The frozen totient bound and the original $P_0$ Euler divisor $>37/5$ now give
$
F_a(j)\le \frac{891}{3700}D_j(a)
 \left(\log a+\log2+2\log j+\frac{251}{1782}\right).
$
This is an Euler upper bound on a set of admitted integers. It includes all powers of the allowed primes and uses the same anchor $a$ at every layer. Frozen totient/cofactor input: theorem index Wave 325 source `COFACTOR_SELF_CONTAINED.md`.

For $27225<a\le524288$, the exact sieve proves
$
10\sum_{j=1}^{12}\frac{1-D_j(a)}{j(j+1)}\ge 2.155.
$
It minimizes the **sum for one common anchor**, across all 497063 integer anchors in that range. The minimum directed output is `2155075942` in $10^{-9}$ units, attained at `327600`. Since $\log a>10$ and $\sum_{j\ge1}\log j/[j(j+1)]\le1$, this proves
$
\boxed{C(a)\le \frac{891}{3700}(\log a+3-2.155)
       \quad(27225<a\le524288).}
$
Orders outside this range retain the old bound. The layers above $j=12$ retain their full original payment.

An actual omitted prime in the improved range is $67158649$, with axis orders $90267,60178$ and joint order $180534$. At $a=90267$, panel primes $5,13,17,41$ have quotients $4,1,16,8$, respectively. Independent direct cycle enumeration gives the following excluded counts and downward log sums.

| Anchor | Layer $j$ | Excluded primes | Log sum in $10^{-9}$ units |
|---|---:|---:|---:|
| 327600 | 1 | 649 | 274803072 |
| 327600 | 12 | 585 | 221767568 |
| 90267 | 1 | 706 | 783419546 |
| 90267 | 12 | 694 | 464077518 |

### Transfer to the frozen ledger

With $m=\max(a,b)$, keep the actual $m$-layers. Set $G(x)=(\log x+3)/x^{2/3}$, $M=524288$, and use the decreasing upper envelope
$
\widetilde G(x)=
\begin{cases}
\max\{G(M),(\log x+3-2.155)/x^{2/3}\},&x\le M,\\
G(x),&x>M.
\end{cases}
$
The constant branch makes the cutoff monotone. The cofactor saving applies throughout $m\le M$, since $a\le m$.

I recomputed both the common-order integral and the $h/m\in\mathbb N$ gap credit with $\widetilde G$. The directed integral ceiling is `423372148090689461` and the newly rounded-down gap credit is `2277398855707532`, yielding the net payment in the table. The strict replay’s once-rounded window payments were `82112039681070223` and `82079921958431193`. Each receives the original `224201585006408+2` head and reserve.



### Reproduce

Use exact #2560 weighted hexagon tree (head f325c17cc9fb90c74a129c3ffc346245afd73f85) with its pinned antecedent files under their original relative paths. Then execute `python3 -I -B a303656-stage-L20-ranked/replay_L20_cofactor_exclusion.py . full hex` from the parent directory.

### Why the anchor can be transferred to the maximum

The kernel after summing the mixed companion is bounded by a constant times
(C(a)m^{-2/3}h^{-2/3}), not (C(m)m^{-2/3}h^{-2/3}).
On (mle M) we have (27225<ale mle M), so the certified
(C(a)) bound with its anchored saving applies and (log alelog m).
When (m>M), retain the original baseline regardless of (a).
No relabelling or use of a base-five cofactor estimate is needed.
Both the cutoff plateau and the original high side are decreasing,
and the exact same plateau is used on the directed area and the signed rebate.
