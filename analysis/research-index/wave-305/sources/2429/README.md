# The literal finite fibre obstruction at a large terminal anchor

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Run `python3 -I -B replay.py`. This is an obstruction to transferring uniform smaller-anchor corrections, not a counterexample to the individual whole-window bounds.

The periodic posterior bound extends to **every actual terminal anchor $p>2^{50}$ in #2418**. The finite-prefix bound does not extend uniformly to fixed anchor fibres. At the actual $s=62$ anchor
$
p=1152921504606843299,
$
the four-or-more selection error alone exceeds $7.04525\cdot10^{-6}$ on a literal two-label fibre. That is more than 9,500 times the corresponding $P=7$ allowance. The verified whole-window caps are unchanged. [Pinned #2418 proof and scaler inputs](https://github.com/Samsen879/a303656/tree/147a9b88e92c170be877ff265f33582a32a116a2)

### All terminal anchors in the periodic law

Keep the actual subpanel $35801<q\le2^{24}$, $q\equiv3\bmod4$. Every such prime belongs to both certified $Q_I$'s. On either axis $b=9$ or $5^{18}$, group by the largest prime $r$ of $\operatorname{ord}_q b$. The periodic argument only needs to mark a group as shared when $r\mid\operatorname{ord}_p b$. If $r$ is absent from the anchor order, selecting at least one member of that group forces the residual order to contain $r$. Distinct absent primes multiply in the same shared exponent clock.

For a terminal anchor supplied by $q_Z$, use $b=9$ and $\operatorname{ord}_p 9\mid(p-1)/2$. This gives the sum-of-binary-costs budgets 58 and 60 at the two fixed points. If $p>Z$, literal membership in $Q$ gives at least one of $\operatorname{ord}_p3\le H_3$ and $\operatorname{ord}_p5\le H_5$. Use the certified axis for that anchor. This covers the entire terminal partition arising from the two order reservoirs, including primes supplied by both.

| Actual terminal anchor class | Axis | Budget | Periodic upper factor |
|---|---:|---:|---:|
| $p\le Z,\ s=62$ | $9$ | 58 | $804668132/10^9$ |
| $p\le Z,\ s=63$ | $9$ | 60 | $804946364/10^9$ |
| $p>Z,\ p\mid L_3(H_3)$ | $9$ | 30 | $800656703/10^9$ |
| $p>Z,\ p\mid L_5(H_5),\ s=62$ | $5^{18}$ | 28 | $800504868/10^9$ |
| $p>Z,\ p\mid L_5(H_5),\ s=63$ | $5^{18}$ | 19 | $799099133/10^9$ |

The calculation retains the positive posterior product on the subpanel and bounds its other factors by one. For $24\le j\le50$, it gives the periodic comparison
$
g_{\rm in}A_j+(g_{\rm term}-g_{\rm in})A_{50},
\qquad g_{\rm in}=803457356/10^9,
$
with $g_{\rm term}=804668132/10^9$ or $804946364/10^9$ at the respective fixed points. This follows by splitting the **same positive anchor sum** at $2^{50}$ before applying either $A_j$ or $A_{50}$. It leaves the separate signed terminal divisor payment in place.

### A finite anchor fibre that loses the gain

The displayed prime satisfies $2^{50}<p<Z=2^{60}$, $p\equiv3\bmod4$, and
$
\operatorname{ord}_p9=\operatorname{ord}_p5^{18}
=h=576460752303421649,
\qquad p=2h+1.
$
Thus $p$ belongs to literal $Q_I$ at $s=62$. At $X=2^{2^{62}}$, write the label in a fixed phase as $3^{c_0}9^u+5^{d_0}5^{18v}$. The actual base-9 phase prefix has length between $2h$ and $3h-1$, and the base-5 phase prefix has positive length less than $h$. The exact anchor reads $u\equiv h-1\pmod h,\ v\equiv0\pmod h$ therefore leave precisely
$
(h-1,0),\qquad (2h-1,0).
$
The inequalities follow directly from the literal prefix formula using $3/5<\log_3 2<2/3$ and $2/5<\log_5 2<1/2$. They hold for every phase offset in the specified strides.

Pin the opposing label to the first of the two addresses, as permitted in the fixed-read conditioning step. The finite joint collision probability is at least $1/2$ for **every** selected set of intermediate primes, since one remaining label is literally the opposing label. In the periodic comparison, $h$ is prime and exceeds the two orders of every $q<p$, so conditioning at $p$ removes no part of those orders. On the 39,158-prime subpanel through $2^{20}$, the minimum of $\max(\operatorname{ord}_q9,\operatorname{ord}_q5^{18})$ is 505, attained at $q=205031$. Any selection touching that subpanel has periodic collision probability at most $1/505$.

In the **full intermediate expansion**, the probability that at least four of the selected factors come from this subpanel is at least $14146529784591100810/10^{24}$. The formal selection probabilities are $1/(q-1)$. All other selected factors can be left in place, because the identical finite label collides at all of them. Hence the full expansion's four-or-more absolute finite correction on this fibre is greater than
$
\frac{7045251962029033373}{10^{24}}.
$
Even the finite posterior factor on the $2^{20}$ subpanel alone exceeds $0.9302$, by the diagonal half and the bound $\prod_q(1-\pi_q)\ge1-\sum_q\pi_q$. The previous $0.870193$-level comparison cannot be used as a uniform bound on terminal finite fibres.

This addresses fixed-read conditioning. A weighted transfer that averages the actual anchor fibres before estimating their discrepancy remains open. In any such transfer the interval for each literal shift $\sigma$ is $(X-\sigma,2X-\sigma]$, and the whole-window denominator is $\lfloor2X\rfloor-\lfloor X\rfloor$. I did not substitute the periodic factors into either physical scaler or claim a new cap.


