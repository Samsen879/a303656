# Exact H91 signed fold slices and one true low-order exclusion

This result is for the two original fixed folds and their signed capped supports. It does not approximate an actual depth by a formal stock address.

**A fixed norm computation excludes an order family at the actual physical cap in both literal blocks.** The full signed support also splits into three disjoint ninth-phase slices, with exact common depth retained. The support outside the excluded order family remains unresolved.

### Signed support and depth

Write $m\in\{5,25\}$, $n=11$, $N=9d$, and $V=D_{15gd}(38)-1$. At a true prime in block $m$, take the original ordered roots $\alpha,\beta$ of orders $mN,nN$, and put $x=\alpha^m,\ y=\beta^n$. Orient them by $x^{3d}=y^{3d}=O^{3d}$. For $h\mid d$ define
$
J_{um,n}(h)=\operatorname{Nm}_{R}\!\left(D_{umh}(T)-D_{nh}(-356-T)\right).
$

At the assigned trace, the difference factors into the two relative sign comparisons. Raising either comparison to $3d/h$ shows that only the minus sign can contribute for $u\equiv1\bmod3$, and only the plus sign for $u\equiv2\bmod3$. For the certified words $u\in\{1,2,4\}$ at the swapped trace the two residue orders retain different private primes, so both sign factors are units. Thus the norm valuation is exactly the assigned signed word’s valuation. If its residue order divides $h$, the word vanishes through the original common depth by uniqueness of the prime-to-$p$ torsion lift.

Let $\eta=O^d$, $x^d=\eta^a,\ y^d=\eta^b$, and $\kappa=b/a\bmod9$. At $h=d$ the three eligible comparisons are

| $\kappa$ | $u$ | Signed word |
|---|---:|---|
| 1 | 1 | $x/y$ |
| 7 | 2 | $x^2y$ |
| 4 | 4 | $x^4/y$ |

Exactly one contributes. If $\Delta_m$ denotes the literal full block with its original capped valuations, the three $\gcd(\Delta_m,J_{um,n}(d))$ are pairwise coprime and have product $\Delta_m$. For smaller $h\mid d$, each gcd retains exactly the primes in that slice whose indicated word has residue order dividing $h$, with their original capped depths.

This also resolves the eight cells for the two original fold trials, two trace assignments, and two relative signs. On true block 5, trial 5 can contribute only in the assigned minus cell at $\kappa=1$, and trial 25 only in the assigned plus cell at $\kappa=4$. On true block 25, all four trial-5 cells are units, and trial 25 can contribute only in the assigned minus cell at $\kappa=1$.

### Fixed exclusion and replay

At $h=13\cdot17=221$, all six norm gcds against the complete literal $V$ are 1.

| Block | Norm bit lengths for $u=1,2,4$ |
|---|---|
| 5 | 37,897 · 37,897 · 68,903 |
| 25 | 86,129 · 172,257 · 344,513 |

The $u=1$ rows reproduce the prior certificate. The $u=2,4$ rows extend it to the other two slices. **Every actual prime in either block must therefore have a selected signed word whose order contains a stock prime outside $\{13,17\}$.** This exclusion already holds modulo $p$.

The original native folds at $8566145281$ and $67763063787851521$ give sectors 7 and 1, respectively, both at signed depth one. At the first prime an auxiliary comparison $x\mapsto x^4$ gives sector 4 and verifies that $u=4$ passes the minus cell while $u=5$ passes the plus cell. All swapped cells were checked. The native raw orders differ from the literal full-block orders. The nine positives, 47 negative gates, and literal $e=73$ replayed. **$H_B$ remains unknown.**



Replay: `g++ -O3 check.cpp -lgmpxx -lgmp -o /tmp/a303656-h91-fold-check`, then `python3 -I -B native.py --emit | /tmp/a303656-h91-fold-check`. The exact shared native input comes from #2566. Only the six literal norm rows are replayed by this particular driver.
