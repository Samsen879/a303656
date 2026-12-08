# CORE-X2 · Exact sharing and pointwise prime packing

Public starting head e9d089712e1d77bc68365fe9caa7e8c6bf2f0752. The merged
[CORE-X1 proof](../../X01/core-x1/README.md) uses a span cutoff to make
large inert witnesses distinct. In this note inert means any rational
prime congruent to 3 modulo 4, including 3.

## 1. Exact sharing and a lower bound on every subset

Let $S$ be a finite set of distinct genuine shifts $s=3^c+5^d<n$,
let $Y\ge2$, and write $r_s=n-s$. Discard rows already proved bad
by an inert prime $p\le Y$. For each remaining row strip all powers of
primes at most $Y$, leaving $u_s$. Stripping the even inert
valuations, split primes, and 2 preserves the norm decision. If the row
is bad, its distinct odd-valuation inert primes above $Y$ number at
least $k_s=1$ when $u_s\equiv3\bmod4$, and at least $k_s=2$ when
$u_s\equiv1\bmod4$. This follows from the product of the odd prime
units modulo 4. The same argument applies if some additional primes
have already been stripped with an exact norm-preserving proof.

For a prime $q>Y$ to be shared by a group of distinct rows, it must
divide their shift differences. Equivalently the whole group must lie
in a single residue class modulo $q$. Among several such classes
only the class of $n\bmod q$ can be used. This gives the exact
difference-based eligibility condition; odd valuation at each row is
a further condition. Pair-specific cutoffs are the largest eligible
inert factors of $|s-t|$, with an empty list meaning sharing is
impossible. If $n\bmod q$ is known, intersect with its class. If
higher residues are known, discard rows where the known valuation
is even. These updates only reduce the allowed occupancy.

For each nonempty $U\subseteq S$ of remaining rows define
$$
m_q(U)=\max_{a\bmod q}\#\{s\in U:s\equiv a\bmod q\},\qquad
K(U)=\sum_{s\in U}k_s
$$
using the reduced eligible classes if available. Form a sorted list
of slots by repeating each inert $q>Y$ at most $m_q(U)$ times.
Let $b_j(U)$ be slot $j$, or infinity when the slot does not exist.
If every row in $U$ is bad, choose exactly $k_s$ distinct witnesses
from each row. For each real $t$, at most
$\sum_{Y<q\le t}m_q(U)$ of the chosen incidences can use primes up
to $t$, where the sum is over inert primes. Thus incidence $j$ in
sorted order has prime at least $b_j(U)$. Since each row's chosen
primes multiply to a divisor of its $u_s$, necessarily
$$
\prod_{s\in U}u_s\ \ge\ \prod_{j=1}^{K(U)}b_j(U).
$$
A strict reverse inequality for **any** subset forces a genuine
norm. Counting every subset gives a necessary Hall-type condition;
it can allow inconsistent choices of a prime's class across subsets.
One can require a single class per prime and enforce each row's share
of the product budget in a stronger packing relaxation. The obstruction
in §3 satisfies even these simultaneous requirements. For full physical
coverage, equality $s=n$ is already success and duplicates need only
one decision.

## 2. Two exact controls

- At $n=105$, use $S=\{3+1,27+1\}=\{4,28\}$ and $Y=3$.
  Both residuals $101,77$ are $1\bmod4$, and 3 divides neither.
  Their difference is 24, so no prime above 3 is shareable. Neither
  singleton product test succeeds, since both residuals are at least
  $7\cdot11$. Together the strict bound is
  $101\cdot77=7777<7\cdot11\cdot19\cdot23=33649$.
  The old joint span argument at cutoff 24 cannot use both rows:
  77 has odd valuations at 7 and 11. The actual norm here is
  $101=10^2+1^2$.
- At $n=35$, use $S=\{9+5,3+25\}=\{14,28\}$ and $Y=2$.
  The residuals $21,7$ are both bad. Their demands are two and
  one. The prime 7 is shareable, giving the sharp inequality
  $21\cdot7=3\cdot7^2$. Falsely insisting on distinct primes
  across rows would give $3\cdot7\cdot11$ and incorrectly force a norm.

These are two named tests on specified subsets. Neither uses a
census of representations.

The first control is a specialization of a positive infinite family.
Let $m$ be any multiple of 4 in $[104,196]$ with $3\nmid m$, and
let $a,d\ge0$. At the target $n=5^d+m3^{2a}$, use the shifts
$5^d+3^{2a+1}$ and $5^d+3^{2a+3}$. Both residuals are positive.
Their 3-adic valuations are exactly $2a$ and their stripped odd
parts are $m-3$ and $m-27$, both congruent to 1 modulo 4. Their
shift difference is $24\cdot3^{2a}$, so no tail inert prime can
be shared. Each odd part is at least $77$, while their product
is at most $193\cdot169=32617<33649$. The two-row packing
inequality forces a genuine norm at one of the two explicit
exponent pairs, for every $a,d$ in the stated range. This is a
proof from the product bound and requires no norm census. In the
subfamily $m=104$, the unstripped residual with odd part 77
violates the small-prime hypotheses of the joint span bound for
every $a,d$.

## 3. Structural obstruction, even on the full physical menu

Consider the relaxation that knows the exact small-prime part of every
residual through $Y$, the sign of the stripped odd part modulo 4,
the actual residual product budgets, and all possible same-prime
sharing constraints derived from the shift differences. Above $Y$,
a prime can be used as a singleton without proving it divides the
actual residual. This is the information model being tested.

**Claim.** Let $X$ tend to infinity, and allow a cutoff $Y=Y(X)\ge2$
with $\log Y=o(\sqrt{\log X})$. For all but $o(X)$ integers
$n\in[X,2X]$, this relaxation admits an all-bad assignment on the
whole physical menu, even with simultaneous packing and each row's
individual budget. The statement is about feasible formal witnesses.

**Proof.** Put $F_X=\{3^c+5^d\le2X:c,d\ge0\}$, taking distinct
shifts. Its size is $O((\log X)^2)$. For each shift exclude the
integers with $0\le n-s<X^{3/4}$. The total excluded is
$O((\log X)^2(X^{3/4}+1))=o(X)$, and this includes equality.

For the other integers, discard those for which some positive
residual has a $Y$-smooth part greater than $X^{1/4}$. Let
$Z=\max(Y,e^2)$ and $\delta=1/\log Z$. The number discarded is at
most
$$
2X\,|F_X|\,X^{-\delta/4}
   \prod_{p\le Y}(1-p^{-1+\delta})^{-1}=o(X).
$$
Indeed, such a residual is divisible by its smooth part, and for
each candidate smooth divisor $d>X^{1/4}$ there are at most
$2X/d$ positive multiples at most $2X$. Rankin's bound gives the
displayed product. Its logarithm is $O(\log Z)$: the finitely many
primes below 7 contribute a bounded amount since $\delta\le1/2$;
for $p\ge7$, $p^{-1+\delta}\le e/p$, and the harmonic sum over
all integers up to $Y$ suffices. Then the negative logarithmic
term $-\log X/(4\log Z)$ dominates both $O(\log Z)$ and
$O(\log\log X)$. Consequently every positive row on every
remaining target has $u_s\ge X^{1/2}$.

Among all pairwise differences of $F_X$, at most
$O((\log X)^5)$ distinct primes occur, since there are
$O((\log X)^4)$ pairs and each difference has at most
$\log_2(2X)$ distinct prime factors. Take
$R=\max(2Y,(\log X)^7)$. The prime number theorem modulo 4, in the
form of the fixed $q=4,a=3$ theta estimate recorded in the
[public pointwise scout, §6](../../../rounds/R05/S4-E-PTW-SCOUT/original/W4-R05-S4-PTW-SCOUT.md),
gives $\gg R/\log R$ inert primes in $(R,2R]$. After removing
all primes dividing any pairwise difference, there are still at
least $2|F_X|$ for large $X$. Choose distinct fresh primes from
that pool, one for each sign-3 row, two for each sign-1 row. Always
$(2R)^2<X^{1/2}$ eventually. Thus even the largest chosen row
product fits under its actual $u_s$. Rows with an already known
small bad prime can use that exact witness and need no fresh
ones. Each fresh prime is used only once, and could not be shared
by any two rows of the entire physical triangle. Hence all the
packing constraints hold simultaneously, including those on each
subset. This proves the claim.

The size slack is on the same actual target and menu. The assigned
fresh primes need not divide the residuals. CRT can realize the
fresh singleton prescriptions on a different target, but supplies
no height bound that would keep that target's menu fixed. Actual
target residues at sufficiently large primes, or stronger
arithmetic input coupling their incidence to the absolute target,
are outside this obstruction. In particular the claim produces
neither a counterexample nor an obstruction to full factorization.

## 4. Alternate exact route via a 3-adic strip

For a fixed $d$, put $v=v_3(n-5^d)$ when $n>5^d$.
If $c<v$, then $v_3(n-5^d-3^c)=c$; if $c>v$, it is $v$.
If $v$ is odd, only the even $c<v$ and the cancellation case
$c=v$ can then succeed. An equality pair necessarily falls in
the cancellation case. This closes arbitrarily high $c$ without
packing and leaves a literal finite remainder for each such column.

For example, take $n\equiv499\bmod53361$ and
$d\equiv0\bmod2310$, with $n>1$ and $d,c\ge0$. The period
2310 is a common multiple of the orders $6,42,55$ of 5 modulo
$9,49,121$. Thus $5^d\equiv1$ modulo all three. For $c\ge2$
one gets residual $3\bmod9$, for $c=0$ one gets $7\bmod49$,
and for $c=1$ one gets $11\bmod121$, using
$499\equiv4,9,15$ modulo the respective moduli. These residues
exclude equality and give valuation one on every positive physical
residual in this infinite exponent strip. The strip excludes only
one class of $d$; a compatible argument covering the remaining
classes is missing. The proof works with the original exponents and
does not use the packing relaxation.

## Replay

From the repository root run
`sh analysis/wave4/codex/X02/core-x2/replay.sh`.
The controls and independent checker apply only to the two finite
packing examples and the three congruences underpinning the symbolic
strip. The structural result is proved above; it has no scan.

=== TASK CARD ===
Task: X02 · CORE-X2 exact prime sharing
Result (one sentence): Exact sharing strengthens the product test, and the resulting relaxation remains all-bad feasible on almost every full physical triangle for the stated small-prime cutoffs.
Exact scope computed or checked: Two named packing controls, a positive infinite family, one symbolic exponent strip, and a proof for log Y = o(sqrt(log X)).
Certificates and independent checks: Subset packing proof, smooth-part obstruction proof, fibrekit controls and an independent arithmetic replay.
Mismatches / failures / UNKNOWN items: Large-prime target incidence and the original all-n conjecture remain open.
How to verify (one command): sh analysis/wave4/codex/X02/core-x2/replay.sh
Cost (wall clock, peak memory): 1.122 seconds and 20,464 KiB for the recorded replay.
Out-of-scope leads (at most 3 lines): Actual large-prime incidence and extension beyond the restricted exponent strip.
=== END CARD ===
