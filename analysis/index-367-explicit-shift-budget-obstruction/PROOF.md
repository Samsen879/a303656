# Where the explicit #1548/#1554 shifted-error bill cannot pay #3503

## Exact scoped conclusion

Use the actual window X<n<=2X and either its whole denominator or
one fixed mod-216 slice. Feed #3503 its fibre-mean lower bounds from
the explicit #374 uniform mean envelope and its one raw upper moment
from the literal additive formula in #1548 or the audited #1554
version. There is **no payment through this particular combination**
of bounds for either original #367 target cap anywhere in

    e^9 <= X <= 2^(320*2^257 - 13856).

This holds for every allowed profile modulus Q in this combination,
not just a failed choice of Q. In a fixed slice take Q to be the
actual multiple of 216 that indexes its constituent cells, as in
#3503. No bound for the actual moment from below is inferred.

## Comparison with the exact moment threshold

Use #1548/#1554 normalization V_X, so the actual raw moment is
B=sum_{X<n<=2X} V_X(n)^2. Set C=ln X, N=floor(2X)-floor(X), and
N_r=floor((2X-r)/d)-floor((X-r)/d), d=1 or 216. The certified
cell lower bounds are m_a=max(0,pi H_Q(a)-eta(X,Q)), or weaker
ones, with eta>=510 Q^2/C and H_Q<=Q. Thus all m_a satisfy

    m_a <= max_{y>=0}(pi*y - 510*y^2/C) = pi^2 C/2040.

If all m_a vanish, the threshold cannot exclude a positive zero
count. Otherwise Q<pi C/510<C<X/4. For X>=e^9, all target
slices under consideration have N_r>=18 and Q/d<=N_r/2.
Each full profile cell of size N_a can be assigned floor(N_a/2)
zeros while retaining at least half its entries. The capacity in
the target slice is at least (N_r-Q/d)/2>=N_r/4.

Either #367 target c is below 1/1000, so K=ceil(c N_r) fits in
this capacity. Construct an abstract admissible array by assigning
exactly these K designated zeros and placing the appropriate
constant value on the survivors of each cell to realize the
assigned lower means. Other cells sit at their baseline means.
The resulting raw square sum is at most 2 sum_a N_a m_a^2.
This includes all outside-slice baseline costs, as required by
#3503. Hence the critical raw square sum needed for K exceptions is
at most

    B_crit/(pi^2 X) <= 2N/(pi^2 X) * (pi^2 C/2040)^2
                     <= 4 pi^2 C^2/2040^2 < C^2.

This upper ceiling for the *critical* budget allows the recipe's
payment to be ruled out without enumerating any profile.

## The named shifted-error term already exceeds it

The raw inequality in #1548, and the corrected audited use in
#1554, both have the positive term 10^30 D X^(-1/32) in the
upper bound normalized by pi^2 X, where D=2^(10*2^257).
At the stated upper endpoint of the range, D X^(-1/32) is at
least 2^433, and it only grows as X decreases. Since 10^30>2^99,
this term alone is strictly bigger than 2^532. Meanwhile
C<log_2 X<2^266, so C^2<2^532. All other terms in the quoted
upper expression are nonnegative. Even optimistic deletion
of all remaining bills cannot make that expression less than
B_crit in this range.

This is a lower bound on a particular **upper-bound expression**.
It says nothing adverse about the actual shifted moment, a
sharper explicit raw bound, a different physical certificate,
or validity of #367's limiting statement.

## Literal nonintegral instance and provenance boundaries

Let A=2^(2^77), X=A+1/2, and write A=216 b+184. Then actual
floor endpoints give N=A+1. The denominators for r=23,71,131,179
are b+1,b+1,b+1,b respectively. The short replay computes these
via modular exponentiation, without materializing A, and checks
all rational/exponent inequalities used above.

#197's O(X^(3/4)) shifted asymptotic has no boxed numerical
multiplier. #1548/#1554 provide a different, fully explicit
shifted input, so the missing input here is a **sufficiently
small** actual budget, rather than the mere existence of one.
#3395 bounds a Gaussian annulus/mixed term and is a distinct
interface from the ambient raw shifted square moment of #3503.
The separate #1554 symbolic finite theorem for slices 71/179
uses a different transfer and base cap. The first guard in its
own displayed exponent K is already 28,608 larger than our
log_2 X ceiling. There is no conflict and no new effective
every-real onset for #367.

## Replay

    python3 -I -B verify.py | diff -u EXPECTED.txt -
    sha256sum -c SHA256SUMS.txt

For byte authentication, stage the sources specified by
ANCHORS.json and add --source-dir DIR. No old arithmetic engine,
label-family census, or sampled error calibration is used.
