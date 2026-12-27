# CORE-X5 · Full-menu CRT completion and a panel barrier

Public base 56d6c1243, containing CORE-X4. This note freezes every
distinct legal shift inside an open gap. It uses four windows and
runs no target interval search or factor jobs.

## Exact completion lemma

Let $(l,u)$ be an open interval with no shift in it. For any
integer $n$ strictly inside, the physical menu consists of all
distinct shifts $s\le l$, and every residual is strictly positive.
Suppose one residue class $a\bmod M$ certifies all but $k$ shifts
as nonnorms for every target in the class in this gap. Label the
survivors $s_1,\dots,s_k$. Choose distinct inert primes $q_i>k$
coprime to $M$ and impose $n\equiv s_i\bmod q_i$. CRT gives one
class $b\bmod D$, where $D=M\prod_i q_i$.

On the progression $n=b+jD$, the condition $q_i^2\mid n-s_i$
holds at exactly one $j\bmod q_i$: dividing the linear congruence
by $q_i$ leaves coefficient $D/q_i$ invertible modulo $q_i$.
In any $k+1$ consecutive lifts, $q_i>k$ can therefore spoil at
most one. There is a lift that spoils none, and each surviving shift
then has valuation exactly one at its assigned inert prime. If
$u-l>(k+1)D$, the first $k+1$ lifts strictly above $l$ all lie
strictly below $u$. The valid lift is an actual counterexample.
For $k=0$ this reduces to an interior lift of the original class.

The factor $k+1$ in the union-bound argument matters. In a
synthetic two-shift congruence test take shifts 2 and 4, an odd
target, and fresh primes 3 and 7 respectively. Successive candidate
lifts are 11, 53, 95. The first fails at 3, the second fails at 7,
and the third has both exact valuation-one certificates. The test
concerns the lifting step alone.

A grouped variant replaces one prime per survivor by one prime per
group, using distinct primes coprime to $M$. All shifts assigned
to $q$ must have the same residue
modulo $q$. If they occupy $h_q$ different residues modulo
$q^2$, they forbid $h_q$ lift-index residues modulo $q$. Thus
for any positive integer $J$ with
$$
\sum_q h_q\left\lceil J/q\right\rceil < J
$$
one lift in each block of $J$ works. The sufficient open-gap
width is now $J M\prod_q q$. This can save factors when differences
between survivors have suitable inert divisors.

## Four exact windows

Take $X=10^3,10^6,10^9,5\cdot10^{11}$. In each $[X,2X]$
insert all shifts and the two endpoints, then choose the leftmost
widest open gap between successive cuts. Use the panel
$32,9,49,121$, whose product is $M=1707552$ (21 bits). A
row is blocked if its residual is outside the literal sum-of-two-
squares residues at some panel component. This definition includes
all local exclusions at those depths. Optimize the number of survivors
over every class modulo $M$, breaking ties by the lexicographically
least residue tuple in the displayed panel order. Then assign the
smallest available fresh inert primes greater than $k$ in increasing
order of the surviving shift.

| Open gap | Distinct shifts | Optimal survivors $k$ | Panel residues | Bits of $D$ | Bits of $(k+1)D$ |
|---|---:|---:|---|---:|---:|
| (1354, 2000) | 34 | 2 | (0, 2, 2, 17) | 30 | 32 |
| (1000000, 1594324) | 116 | 16 | (8, 8, 42, 30) | 118 | 123 |
| (1608123614, 2000000000) | 278 | 44 | (0, 2, 7, 32) | 365 | 371 |
| (500000000000, 762939453126) | 424 | 61 | (0, 2, 7, 50) | 531 | 537 |

The smallest window's two survivors are 126 and 652. The
[exact window data](windows.json) list every survivor for all four
windows, the chosen fresh primes, and the CRT representatives.
The selected base classes have respectively 0, 0, 229, and
153986 interior lifts before assigning fresh primes. In each
window the specific completed class has zero interior lifts,
even before checking prime squares. The width test is out
of reach for the prescribed ungrouped rule throughout this pilot:
the smallest possible cost increases with $k$, and the table
already uses optimal $k$ and smallest possible fresh primes.
Different classes or prime choices could still produce a lucky
lift despite failing the sufficient width test. The grouped
variant was derived here and is outside the enumerated pilot.

The builder deduplicates local bitmasks and the independent
verifier enumerates all 1,707,552 raw residue tuples per window.
Both reconstruct the complete menu. In the verifier a literal
double square enumeration constructs the local norm classes.

## A fixed-panel obstruction at every depth

**Theorem.** Let $P$ be a fixed finite set of inert primes
greater than 3. For each $p\in P$, let $m_p$ be the order of
25 modulo $p$. Suppose one can assign a prime divisor
$\ell_p\mid m_p$ to each $p$ so that no prime $\ell$ is
assigned more than $\ell-1$ times. Uniformly for integers
$n\in[X,2X]$, there are $\gg_P(\log X)^2$ distinct genuine
shifts below $X$ whose residuals are local norms at every
power of 2, 3 and every $p\in P$, for all sufficiently large
$X$. The condition on the assignment is a capacitated Hall
condition, obtained by making $\ell-1$ slots for each prime
$\ell$. For example the panel $\{7,11,19,23\}$ admits
the assignments $3,5,3,11$ for orders $3,5,9,11$,
respectively. The pilot panel is a subpanel.

**Proof.** First choose a parity of $d$ making
$5^d\not\equiv n\bmod3$, which is possible since the two
parities produce the two units. Use $c=1$ or $2$ provisionally.
For each fixed parity, as $d\bmod8$ varies, $5^d\bmod32$
runs over the four residues in the associated class modulo 8.
The choices of $c$ change the residual modulo 8 by 2.
For each starting residue $r\bmod8$, at least one of $r,r+2$
lies in $\{0,1,2,4,5\}$. In these classes one can pick
$d_0\bmod8$ giving a residual modulo 32 whose valuation is
at most 3 and whose odd unit is $1\bmod4$. Explicit admissible
representatives modulo 32 for those five classes are $8,1,2,4,5$.
This implies local representability at every power of 2:
an odd unit $1\bmod8$ is a square modulo every dyadic power,
an odd unit $5\bmod8$ is a square plus 4, and multiplication by
2 preserves the norm property. The square assertion follows from
lifting a square root modulo 8 one bit at a time by adjusting the
root by $2^{j-1}$ in the lift from modulus $2^j$ to $2^{j+1}$.

Keep $c$ in the chosen class modulo 8 and modulo all the orders
of 3 at the primes of $P$, with $c\ge1$. This preserves the
dyadic choice, keeps the residual nonzero modulo 3, and fixes
the contribution of $3^c$ modulo each $p$. Write $d=d_0+8b$.
As $p-1$ is twice an odd number, the order of $5^8$ is $m_p$.
Therefore each $p$ forbids at most one class of $b\bmod m_p$
if the residual is to be a unit. Avoid its projection modulo
$\ell_p$. For each $\ell$ there are at most $\ell-1$ residues
to avoid. Choose an allowed class for each $\ell$ and use CRT to
fix a single class of $b\bmod\prod_\ell\ell$. All resulting
residuals are units at 3 and the primes of $P$. Units modulo an
odd prime are sums of two squares by the intersection of the two
sets of $(p+1)/2$ square residues, one translated with sign
reversed. At least one coordinate is nonzero modulo the prime,
so the representation lifts to each higher depth by successive
adjustments of that coordinate.

There are $\gg_P\log X$ values of $c$ in its fixed-period class
with $X^{1/2}<3^c\le X^{3/4}$, and $\gg_P\log X$ values of $d$
in its fixed-period class with $5^d\le X^{1/3}$. All their shifts
are below $X$ for large $X$. Two different $c$'s give disjoint
ranges of shifts because their powers differ by at least
$2X^{1/2}$, and within a row the 5-powers are distinct. This
proves the bound on distinct shifts.

For such a fixed panel, no choice of its prime-power depths can
block the full locally admissible menu at large height, even if
the depths grow. The ungrouped completion rule then needs at
least $\gg_P(\log X)^2$ fresh primes. Their product alone exceeds
$X$ for large $X$, so no gap inside $[X,2X]$ meets the
sufficient-width criterion. This is a barrier to these certificates
and to this ungrouped guarantee. Local acceptance at this panel
does not prove a genuine norm. Grouped completions or panels
outside the assignment condition remain unresolved.

## Replay

From the repository root run
`sh analysis/wave4/codex/X05/core-x5/replay.sh`.
To regenerate the exact data run
`python3 -I analysis/wave4/codex/X05/core-x5/build.py`.

=== TASK CARD ===
Task: X05 · CORE-X5 all-window CRT test
Result (one sentence): The completion threshold is valid, and a fixed-prime assignment criterion forces quadratically many logarithmic survivors beyond the width guarantee of ungrouped completion.
Exact scope computed or checked: Four deterministic windows below $10^{12}$ and every class of the panel modulus, plus a synthetic lift control.
Certificates and independent checks: Literal local norms, exhaustive independent residue-class optimization, and exact CRT lift arithmetic.
Mismatches / failures / UNKNOWN items: No lift for the four chosen completions; grouped completion, other panels, and A303656 remain open.
How to verify (one command): sh analysis/wave4/codex/X05/core-x5/replay.sh
Cost (wall clock, peak memory): 1.893 seconds and 8,960 KiB, recorded in replay.txt; zero factor jobs.
Out-of-scope leads (at most 3 lines): Exact grouped completion at a feasible height.
=== END CARD ===
