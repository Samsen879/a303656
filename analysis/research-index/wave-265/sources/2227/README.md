# Exact shared rank certificates across head signatures

Run python3 -I -B -O rank_runs.py with Python 3.10+.
No previous artifact is required. No external packages are used.

Model: declare a minus product A with cost-labelled exact divisors a,
and a plus product S with two cost-labelled half lists x|TL, v|TR,
where TL*TR divides S. The supplied lists can come from the min-plus
product DP. The checker verifies divisibility and merges only equal
exact products by minimum cost. It does not claim whole-divisor
coverage from a supplied list. Use limits lo<=U<=hi, head set mod M
and total cost budget. Set d=xv,e=S/d,b=A/a and
2U=a^2+b^2+d^2+e^2. For n=C0+U^2,H=C0+B^2, ordinary height means
lo=B+1,hi=floor sqrt(2B^2+C0). Costs must be nonnegative integers.

Rank proof: convert the exact quadratic inequalities to one or two
height slabs in d, as in the earlier checker. For each fixed x and
right cost layer, translate a height slab to two cutpoints in v.
Sort all cutpoints, without grouping by minus head signature.
Each cutpoint t has rank #{v<t} in the uncolored sorted right list.
For a consecutive run of cutpoints sharing rank j, check that the
smallest exceeds v[j-1] and the largest is at most v[j], omitting
sentinel comparisons when j=0 or j=len(v). The verifier checks all
run coverage and exact height/predicate membership of emitted pairs.
The resulting rank cuts partition the right list, and row windows
are exact unions of these pieces. Color labels then restrict each
row window independently.

With E distinct cutpoints and R distinct ranks, there are exactly R
canonical run records. Thus R<=min(E,1+right-list size). Across an
instance this is a rank-record bound, not a bound on output pairs,
head inputs, or overall time. Equal rank is the exact sharing
criterion for this consecutive-run representation. Cutpoints need
not be numerically equal or have the same head signature. If every
consecutive pair is separated by a right product there is no such
compression. Declared half lists and output pairs can be exponential.

For the head calculation label each right product with both
v^2 mod 2M and (TR/v)^2 mod 2M using exact division. The left weights
are x^2 and (S/(x TR))^2. Their dot product gives d^2+e^2 mod 2M
because e=(S/(x TR))*(TR/v). The identity needs no inversion and works
for nonunits. Grouping right products by this label is an indexing
operation, not deletion of physical products. An exact post-predicate
can still read both coordinates on either axis.

Growing constructive family: let L=(2k)! and q_i=1+(4k+i)L for
1<=i<=2k. They are pairwise coprime, since a common divisor is coprime
to L and must divide j-i. Set A=S=product(q_i). Choose one member
from each adjacent pair on both axes, fixing q_1 in the first pair.
The half lists encode this restriction. Put t=a^2/A, or d^2/A.
Since adjacent factor ratios are <=1+1/(4k), t is in [3/4,4/3],
using the binomial expansion bounded by the geometric series with
ratio 1/4. Hence K=a^2+(A/a)^2 and P=d^2+(S/d)^2 are in
[2A,25A/12]. All cells have ordinary height for B=2A-1,C0=25,
and all coordinates and the relevant numerators have correct parity.
K values are distinct: equality forces the same unordered pair
(a,A/a), and the fixed orientation excludes swaps. Use M=3A and
heads={K}. All diagonal cells U=K pass. The midpoint of two consecutive
K values is an integer, lies between them, and fails the head;
there is no wrap. Thus the head condition is nontrivial.

All right products in each left list are inside every row window,
so the only queried ranks are 0 and the right-list size. Even when
separate proofs emit ranks only for rows with a head hit, each left
list has at least as many such rows as right products, by the
diagonal. Under a balanced split the saving in endpoint records is
at least 2^ceil((k-1)/2). The k=9 replay has 256 head signatures and
16 left lists, with 8192 ordinary separate endpoint checks versus 32
shared run records. Even separate head-positive rows alone require
512 endpoint checks. The 256 hits are all diagonal, verified by an
independent full Cartesian check, so each allocation is the sole
hit under its own single head U mod M. In general, arbitrary final
predicates that can distinguish the exact physical allocation
can force any feasible allocation to be the sole witness. A merge
requires exact equality or separately proved dominance for those
predicates. Shared rank evidence does not give that dominance.

Nonunit control: A=10100,a=100,S=96,B=10500. Products d=32 and 96
are both active, congruent mod 16, and have e=3 and 1. Their U values
are 10617 and 14709, so modulo 8 the heads are 1 and 5. This directly
rejects a residue-only quotient rule. Dropping a rank record or
falsifying a rank is rejected. A separate local oracle checked 200
weighted charts with nonunit factors. This is a constructive family
and a toy counterexample, with no new native D=1 or global claim.
