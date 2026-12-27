# CORE-X3 · Actual exponent-triangle discriminator

Public base e9d089712e1d77bc68365fe9caa7e8c6bf2f0752. Let
$N=191900462675400155110$ and $M=1802509632$. The only
targets are $N,N-M,N+M$, all congruent to 1646879206 modulo $M$.

## Three equal-size samples

For each $n$, order the $L$ distinct shifts $s=3^c+5^d\le n$
in increasing order. Use the first 32 shifts, the 32 shifts with
one-based ranks $1+\lfloor j(L-1)/31\rfloor$ for $0\le j\le31$,
and the last 32 shifts. The evenly spaced sample uses rank spacing
and includes both endpoints. A hit means a checked norm or equality.

| Target | Early hits | Even hits | Boundary hits | Full norm shifts | First norm rank | Last norm rank |
|---|---:|---:|---:|---:|---:|---:|
| $N$ | 0 | 0 | 2 | 45 | 378 | 1279 |
| $N-M$ | 2 | 0 | 1 | 79 | 17 | 1279 |
| $N+M$ | 2 | 1 | 2 | 65 | 13 | 1265 |

Each target has 1,287 legal pairs, 1,286 distinct shifts, no
equality, and no unknown residual. The sole duplicate shift value
is 28, from $(1,2)$ and $(3,0)$. At $N$ the remaining
1,241 shifts have a certified odd inert valuation. Its first norm
has the explicit identity
$$
N=2999277057^2+13524230097^2+3^{23}+5^{10}.
$$
The two boundary hits have ranks 1265 and 1279. Rank 1279 is
$(c,d)=(32,29)$, with residual
$5634094732115600144=1469826112^2+1863788060^2$.
In particular the last seven distinct shifts all fail at the pin,
even though the last 32 succeed. The last 21 all fail at $N+M$.
These exact outcomes establish finite differences in sample
behavior, without giving a uniform rank-32 conclusion.

## Two rigorous limitations of truncated windows

**Fixed early prefix.** The early miss at the pin extends to an
infinite family in the same target progression. More generally,
let $S$ be any fixed finite set of distinct genuine shifts
omitting $t=3^{23}+5^{10}$. For each $s\in S$, choose a different
prime $p_s\equiv3\bmod4$ coprime to $M$ and not dividing $s-t$.
There are infinitely many such primes, by applying the usual
$4\prod p-1$ argument after including the finitely many excluded
inert primes. Prescribe $n\equiv s+p_s\bmod p_s^2$. The resulting
condition on $n-t$ is a unit modulo $p_s^2$, so it is a sum of
two squares modulo $p_s^2$. For completeness, the squares modulo
$p_s$ and their translate by the unit with sign reversed each
have size $(p_s+1)/2$, so they intersect. One of the two square
coordinates is nonzero modulo $p_s$, and adjusting that coordinate
by a multiple of $p_s$ lifts the solution modulo $p_s^2$.

Modulo $M$ use the displayed norm coordinates for $N-t$.
Applying CRT to each coordinate yields representatives $A,B$
modulo $D=M\prod_s p_s^2$. Then
$$
n_j=t+(A+Dj)^2+B^2
$$
is in the target progression, has a genuine norm at $t$, and
eventually has strictly positive residual of valuation one at
$p_s$ for every $s\in S$. In particular $S$ may be the first
32 shifts, which then remain the first 32 at every large $n_j$.
This construction does not transfer to rank samples that move with
the physical upper endpoint.

**Boundary in additive distance.** The same quadratic sequence
gives a separate obstruction for additive windows. For any
nonnegative $H(X)=o(X/(\log X)^2)$, there are targets in this
family in every sufficiently large dyadic interval $[X,2X]$
with no legal shift in $[n_j-H(X),n_j]$. Indeed there are
$\asymp_D\sqrt X$ such targets in $[X,2X]$, and consecutive ones
there are spaced by $\gg_D\sqrt X$. At most $O((\log X)^2)$
distinct shifts $s\le2X$ can contribute. Each interval
$[s,s+H(X)]$ captures at most $O_D(1+H(X)/\sqrt X)$ sequence
points. The union therefore contains $o(\sqrt X)$ of them.
Every target in this family still has the explicit norm at $t$.
This rules out a general implication from full success to a hit
in a thin fixed-distance window. It leaves the moving
largest-32-ranks question open.

## Certificate format and budget

The builder enumerates with powered exponent loops. It uses GNU
factor with a 20-second timeout for each subprocess, accepts an odd
inert witness only with a recursive prime proof, and constructs
norm coordinates by Cornacchia and Gaussian multiplication.
Timeouts give unknown. The standard-library verifier uses an
independent multiplication-and-break enumeration and checks
literal square coordinates, exact valuations, and recursive
Lucas certificates. Each odd prime certificate supplies the full
factorization of $p-1$ and an element of order $p-1$ modulo
$p$. This implies primality because a composite $p>2$ has
$\varphi(p)<p-1$. No factoring is needed for verification.

Each line of verdicts.jsonl describes one target and gives verdicts
in the independently reconstructed shift order. primes.jsonl
supplies the recursive primality data. The saved build used at
most 4,217 factor calls on these same three targets and their
certificate inputs, with 7.817 seconds of elapsed wall time.
The independent verifier checks the reported counts and pinned
identity directly from the supplied certificates.

=== TASK CARD ===
Task: X03 · CORE-X3 complete exponent-triangle discriminator
Result (one sentence): At the pinned target the boundary-32 sample finds two norm shifts while early and rank-even samples find none, and complete certification finds 45.
Exact scope computed or checked: Three specified targets in one progression, all their legal exponent pairs, and two proved limitations for truncated windows.
Certificates and independent checks: Square coordinates, odd valuations with recursive Lucas prime proofs, and independent triangle enumeration.
Mismatches / failures / UNKNOWN items: Zero unknown rows; uniform success of the largest-32-ranks sample and the all-n conjecture remain open.
How to verify (one command): sh analysis/wave4/codex/X03/core-x3/replay.sh
Cost (wall clock, peak memory): Recorded build 7.817 seconds; independent replay cost in check_receipt.txt.
Out-of-scope leads (at most 3 lines): Boundary rank rules in expanding triangles.
=== END CARD ===
