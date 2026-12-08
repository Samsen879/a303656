# CORE-X4 · The largest-32 rank claim fails

Public base ba79d56a8, where [PR #3835](https://github.com/Samsen879/a303656/pull/3835)
is already merged. Use the same progression as
[CORE-X3](../../X03/core-x3/README.md),
$n\equiv1646879206\bmod1802509632$.

## Exact counterexample to the rank claim

The [certificate](certificate.json) stores the decimal target
$n$, two nonnegative square coordinates $a,b$, and 32
triples $(c_i,d_i,p_i)$ in descending shift order. It gives
$$
n=3^{23}+5^{10}+a^2+b^2.
$$
The successful shift is 94152944452, below every listed shift.
The 32 listed shifts are **exactly** the 32 largest distinct legal
shifts, and each residual is congruent to $p_i$ modulo $p_i^2$,
where $p_i\equiv3\bmod4$ is prime. Thus all 32 residuals are
positive and have odd inert valuation. The target is represented,
so this refutes the fixed-rank rule for A303656 while leaving the
all-$n$ conjecture open.

The builder uses one dyadic interval $[2^{1200},2^{1201}]$, chooses
the leftmost widest gap between shifts and interval endpoints, and
constructs one target inside the open gap. It does not inspect a
list of possible target integers. For primes it uses the first
eligible inert prime below 10001 in each row, testing primality
by trial division. A CRT of size 501 bits gives the exact target
in a gap of size 1199 bits. The independent verifier enumerates
all 392,643 legal exponent pairs at the constructed 362-digit
integer. It checks the 32 largest distinct values, their exact
odd valuations, and the one actual norm. It does not need to
classify the other residuals. There were no factor jobs or
timeouts.

## Growing-rank theorem

Fix any constant $0<\gamma<1/4$. For every sufficiently large
real $X$, there exists an integer $n\in[X,2X]$ in the same
progression, represented at the fixed shift $t=3^{23}+5^{10}$,
such that its largest
$$
k=\left\lfloor\frac{\gamma\log X}{\log\log X}\right\rfloor
$$
distinct legal shifts all have positive residuals with exact
valuation one at inert primes. Logs are natural.

**Freeze the ranks.** If $3^c+5^d\in[X,2X]$, one of the two
powers is in $[X/2,2X]$, while the other is at most $2X$.
Each base has only a bounded number of powers in the first
range and $O(\log X)$ in the second. Thus the number of distinct
shifts in the dyadic interval is $O(\log X)$. Inserting the two
endpoints and taking consecutive cuts yields an open gap
$(L,U)$ of length $\gg X/\log X$ with no shift in it. The
legal distinct shift list is identical for every integer strictly
inside this gap. Use its largest $k$ shifts $s_1,\dots,s_k$.
For large $X$ there are more than $k$ legal shifts above $t$
before $X$, already among the shifts $3^c+1$. Consequently
every $s_i$ differs from $t$.

**Choose the witnesses.** Write $M=1802509632$ and $R=\log X$.
The public repo's
[fixed-modulus theta bound for $q=4,a=3$, §6](../../../rounds/R05/S4-E-PTW-SCOUT/original/W4-R05-S4-PTW-SCOUT.md)
gives more than $6R/\log R$ inert primes in $(R,16R]$ for all
sufficiently large $R$. Indeed the theta difference has main term
$15R/2$, has error $o(R)$, and each log weight is at most
$\log(16R)$. For a single $s_i$, at most
$\log(2X)/\log R$ of those primes can divide $|s_i-t|$.
The fixed prime divisors of $M$ and the fewer than $k$
previously chosen primes rule out fewer than the remaining
supply. Choose distinct $p_i$ coprime to $M(s_i-t)$, and
put $D=M\prod_i p_i^2$. Then
$$
\log D\le\log M+2k\log(16R)\le(2\gamma+o(1))\log X.
$$

**Fit an actual represented integer in the gap.** Prescribe
$n\equiv s_i+p_i\bmod p_i^2$. The intended residue
$s_i+p_i-t$ is a unit at $p_i$. A unit modulo an odd prime
square is a sum of two squares modulo the square: the set of
squares modulo the prime and the unit minus that set both have
size $(p_i+1)/2$, so they intersect. At least one coordinate
is nonzero modulo $p_i$ and can be adjusted by a multiple of
$p_i$ to lift to $p_i^2$. Modulo $M$ use the CORE-X3 norm
coordinates $2999277057,13524230097$ at shift $t$. Apply CRT
to each coordinate, giving $A,B\in[0,D)$ such that
$$
n_j=t+(A+Dj)^2+B^2
$$
obeys all desired congruences for every $j\ge0$.

Since $2\gamma<1/2$, $D\le X^{1/2-\epsilon}$ for some
fixed $\epsilon>0$ and large $X$. The sequence starts below
$X$, because $n_0<t+2D^2$. At its first crossing of $L$
the excess is at most $2D\sqrt{2X}+D^2=o(X/\log X)$:
the previous square coordinate is at most $\sqrt{2X}$.
Therefore the first value strictly above $L$ is strictly below
$U$. It has a genuine norm at $t$ and the required exact
valuation-one obstructions on all $k$ top ranks. This proves
the theorem for every sufficiently large dyadic scale.

The dyadic gaps freeze ranks, while the bound on $D$ makes the
CRT construction fit inside the actual gap. Prescribing the
congruences without that width comparison would not establish
the statement about top ranks.

## Replay

Use `sh analysis/wave4/codex/X04/core-x4/replay.sh` from the
repository root. This uses the standard library and the pinned
certificate. To regenerate the certificate, run
`python3 -I analysis/wave4/codex/X04/core-x4/build.py`.
No external factorizer is needed.

=== TASK CARD ===
Task: X04 · CORE-X4 fixed-rank boundary claim
Result (one sentence): One independently certified represented target has 32 consecutive top-rank failures, and a gap-and-CRT theorem forces a growing number of failures on every sufficiently large dyadic scale.
Exact scope computed or checked: One target audit, 392,643 legal pairs, 32 distinct top-rank obstructions, and one genuine norm.
Certificates and independent checks: Exact integer coordinates, prime-square congruences, and complete legal-pair enumeration.
Mismatches / failures / UNKNOWN items: No unknown on any required witness; the other residuals are unclassified and A303656 remains open.
How to verify (one command): sh analysis/wave4/codex/X04/core-x4/replay.sh
Cost (wall clock, peak memory): See replay.txt; zero factor jobs.
Out-of-scope leads (at most 3 lines): Faster-growing rank rules and the all-n conjecture.
=== END CARD ===
