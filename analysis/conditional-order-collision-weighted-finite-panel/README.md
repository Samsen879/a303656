# Collision-weighted finite transport for the coupled order estimate

Frozen base `21ca85cc4eb2058ea165ceedabeb60425532a54d`. Run `python3 -I -B replay.py` to regenerate the directed periodic group computation, all finite charges, the exact transient controls, and the literal denominator. This is a fixed phase/anchor certificate comparison on a genuine subpanel, not a new whole-window ppm bound.

The four-or-more selection error is now paid for the full **39,158-prime subpanel through $2^{20}$**. For every real $X\ge 2^{2^{62}}$, the two-axis finite-window certificate is at most
$
\frac{870192900079724050336190}{10^{24}}.
$
The better single-axis certificate is at least $870205874354034668973140/10^{24}$ before its finite errors. The certified gain exceeds $1.2974\cdot10^{-5}$. This is a comparison of certificates on the specified subpanel. The whole-window cap in #2418 is unchanged.

### Paying the four-or-more error with one selected collision

Use the same phase $3^{2u}+5^{4+18v}$, anchor $P=7$, and primes $35801<q\le2^{20}$, $q\equiv3\bmod4$. The normalized positive factor is
$
\frac{q-2+\mathbf1_{C_q}}{q-1},
$
where $C_q$ means that the two actual labels coincide modulo $q$. Thus the expansion has formal selection probabilities $\pi_q=1/(q-1)$. The underlying exponent coordinates are shared across all selected primes.

Fix the four anchor reads and the full opposing label. On either remaining axis the finite exponent lies in a single arithmetic progression. Put
$
k_q=\max\!\left(
\frac{\operatorname{ord}_q(9)}{\gcd(\operatorname{ord}_q(9),3)},
\operatorname{ord}_q(5^{18})\right),
\qquad
c_q=\frac1{k_q}+\frac1{M_*},
$
where $M_*$ is a lower bound on both finite progression lengths. On the axis attaining $k_q$, fixing the other axis makes a collision specify at most one residual clock position. The finite probability is at most $\lceil M_i/k_q\rceil/M_i\le c_q$, and the periodic probability is at most $1/k_q$.

For each selection $S$ let $e(S)$ be the absolute difference between the finite and periodic probabilities of the **joint** collision $C_S=\bigcap_{q\in S}C_q$, under the same branch. Both probabilities lie in $[0,c_q]$ for every $q\in S$, since $C_S\subset C_q$. Consequently
$
\mathbf1_{|S|\ge4}e(S)
\le \frac14\sum_{\substack{T\subset S\\|T|=4}}\sum_{q\in T}c_q .
$
Taking the formal selection average gives
$
\boxed{\displaystyle
\sum_{|S|\ge4}w(S)e(S)
\le \frac{(\sum_q\pi_q)^3}{24}\sum_q\pi_qc_q.}
$
The factor $1/24$ comes from averaging over the four distinguished choices and bounding the elementary symmetric sum of degree three by the cube divided by $3!$. This uses the actual inclusion of joint collision events and never multiplies their probabilities.

The argument also applies to positive blocks with alternative complete prime powers. Choose at most one option per block, use its full residual order, and sum $\pi_{q,\nu}c_{q,\nu}$ over the options. For a nonunit coordinate, first separate its exact transient exponent values from its stabilized progression. A frozen axis contributes no free clock. The inclusion argument applies on each branch, with its actual finite weight and any bound valid on that branch.

### Directed charges and physical endpoints

The original prefix lengths give $M_3\ge456556915824311402$ and $M_5\ge101457092405402533$ uniformly on the stated real half-line. For degree at most three I retained the earlier error bound. In $10^{-24}$ ticks the payments are

| Term | Directed upper charge |
|---|---:|
| Finite error for at most three selections | $724842718811067549$ |
| Finite error for four or more selections | $741350529927283$ |
| Combined finite error, rounded once | $725584069340994832$ |
| Physical target counting and normalization | $3$ |

The two-axis periodic upper endpoint is $870192174495654709341355$ ticks. Adding the last two charges gives the stated finite certificate.

For each compatible target class modulo $1512$ and literal shift $\sigma$, the endpoints remain $X-\sigma,2X-\sigma$. The exact number of targets in the translated class $r$ is
$
M=\left\lfloor\frac{2X-\sigma-r}{1512}\right\rfloor-
  \left\lfloor\frac{X-\sigma-r}{1512}\right\rfloor.
$
The subpanel product is less than $2^{20\cdot39158}<2^{2^{20}}$ and coprime to $1512$. Thus the target progression differs from its periodic distribution by less than $10^{-24}$ in total variation, uniformly in the shifts. This controls the two-root numerator and the single-root denominator separately. The periodic single-root denominator is at least $1-\sum_q1/q>6/7$, so three ticks cover the ratio. A whole-window cell weight, if used, is exactly $M/(\lfloor2X\rfloor-\lfloor X\rfloor)$.

A small shared-period control uses $X=2^{80}+1/2$, phase $(0,4)$, both base-9 anchor reads equal to 1 modulo 7, and the four complete moduli $27,31,43,121$. The actual fourfold collision probability is $1/18$, while the product of the singleton probabilities is $93925/57395628$. Restricting both base-9 exponents to their stabilized branch changes the joint probability to $1/16$. The control detects both the shared periods and the transient.


## Periodic grouping proof


Fix an anchor modulus $P$, the native phase, and the anchor reads of both labels. In each stabilized branch let $o_i(m)$ be the exact order of the phase base on the unit part of the **complete** modulus $m$, for $i=3,5$. Write
$
K_i(m)=\frac{o_i(m)}{\gcd(o_i(m),o_i(P))}.
$
A coordinate whose exponent has been fixed has $K_i=1$. Each factor in the positive expansion can offer several alternatives, including different complete powers of the same prime. Give it one group index $r$, the largest prime dividing either residual order anywhere in its menu. A factor with no remaining order contributes just the sum of its option weights.

Process the groups in increasing $r$. All earlier groups are free of $r$ on both axes. Within group $r$ keep the current maxima $(a,b)$ of the selected $r$-adic order exponents. An option with exponents $(x,y)$ updates the state to
$
(a',b')=(\max(a,x),\max(b,y))
$
and multiplies its weight by $r^{-\max(a'-a,b'-b)}$. The skip option has $(x,y)=(0,0)$. Sum the terminal weights in each group and multiply the group totals.

To see why this is an upper bound, fix the opposing full label and reveal both reads of the running complete divisor. On the axis with the larger order increment, fixing the other axis makes the new collision equation specify at most one value of the remaining read. The conditional collision probability is at most the reciprocal of that **full** order increment. Projecting the two increments onto the current $r$-parts can only increase the resulting bound. The group product evaluates this projected bound exactly. It uses the order of the groups to eliminate dependence of the **bound** on earlier states. The two native exponent coordinates are shared throughout the collision event.

The loss from projecting has a subsetwise certificate. For one selection $S$, let $m_S$ be its complete lcm, let $D_{\rm full}$ be the product of the larger full increment at every step in the same fixed ordering, and let $D_{\rm proj}$ be the denominator used by the program. If
$
T_i(S)=\prod_r r^{\max_{m\text{ selected in group }r}\nu_r K_i(m)},
$
then
$
D_{\rm proj}\le D_{\rm full}
\le D_{\rm proj}\prod_{i=3,5}\frac{K_i(m_S)}{T_i(S)}.
$
Indeed, write each increment as its charged part $u_i$ times its discarded part $v_i$, apply $\max(u_3v_3,u_5v_5)\le\max(u_3,u_5)v_3v_5$, and telescope. The dynamic program uses at most $(1+\max x)(1+\max y)$ states per group. Contiguous binary options with the same pair $(x,y)$ can be processed together by multiplying their skip weights. Every selection after the first in that class has increment one.


