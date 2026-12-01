# Uniform strict refund using every genuine target modulo 43

This strengthens STRONG_PROJECTION_PROOF.md without changing its winner
rule, its physical address multiplicities, or the actual-integer transfer.
The convex inverse lemma itself is the prior project result in #1177;
the improvement here is to retain all 43 conditional means, including
their correlations with the native five-row seed.

## Pointwise lemma and rounding direction

Let R be the normalized seven-row survival mass conditional on one native
seed and one phase. The frozen computation supplies support ell>0 and a
variance upper bound V, with E R=1. Put b=1+V/(1-ell). The prior inverse
bound has the exact nonnegative slack

    psi(x)=(x-ell)(x-b)^2/(ell b^2 x),  x>b;
    psi(x)=0,                          x<=b.

It is convex. For x>=b, psi'(b)=0 and
`psi''(x)=2/(ell b^2)-2/x^3>0`, so it is also increasing there.
Conditional Jensen gives the valid strict-improvement mechanism

    E(1/R) <= 1+V/(ell b)-E psi(E[R|target43]).          (1)

For fixed x>b, psi decreases when either ell or b increases. The separate
independently verified projection gates therefore allow the uniform pairs

    ell <= 479/500, b <= 251/250,   when c+d is even;
    ell <= 467/500, b <= 401/400,   when c+d is odd.     (2)

These are gates for the same original support/variance inputs, including
the original outward energy rounding; they are not an approximation of a
different local model.

## Genuine conditional means and complete profile coverage

The native phases are (c,d) in {0,1} x {0,...,17}. The seed exponent box
is 315 x5. Its five rows are 7,19,31,11,71. A chosen winner has live count
k>=1095. An active target at 7 would remove one third of the box, leaving
at most 1050 labels, so the winner's 7 row is silent. The 19 row is either
silent or excludes one u mod9, and the 31 row is either silent or excludes
one u mod15. The last two rows have literal target values mod11 and mod71.

Thus every possible selected profile is included among
`10*16*11*71=124960` native states per phase. This is a superset of actual
winners, which is valid for a uniform pointwise lower bound.

For one such state let W(u) count its surviving v mod5 labels at u mod315.
The 43 channel has orders 21 and7. Since gcd(5,7)=1, its second exponent
coordinate remains uniform mod7 after conditioning on the seed. Define

    H_t=sum_(u mod315) W(u)
             *#{v mod7: 3^(c+2u)+5^(d+18v)=t mod43}.

Then `sum_t H_t=7k`, and the exact conditional mean in (1) is

    mu_t=(43/42)*(1-H_t/(7k)).                         (3)

This calculation preserves the shared native exponent variables. The
other six target coordinates average their normalized row factors to one
for each fixed native label; it does not assume independent label images
at different primes.

## The integer gate

Set G=10^6 and m_t=floor(G mu_t). Let l=G L and h=G B denote the integers
from the parity pair (2). Then

    J=sum_(t mod43) floor((m_t-l)*(m_t-h)_+^2/m_t)

satisfies

    E psi(E[R|target43]) >= J/(43 G^2 L B^2).           (4)

The terms with m_t<=h are defined as zero; the code uses max(m_t,1) in
the denominator only to avoid division by zero in those zero terms.
Formula (4) first uses the monotonicity in ell,b, then the monotonicity in
x to round the conditional mean down, and finally integer division down.
No floating point calculation is used. The numerators and complete sums
are explicitly bounded before int64 multiplication.

Over every one of the 124960 states in every one of the 36 phases, the
minimum integer J is exactly

    31529377,  c+d even;
    51873836,  c+d odd.

The resulting exact lower bounds are respectively

    31529377/41524211104000 >759/10^9,
    12968459/10090765253125 >1285/10^9.                 (5)

Root computed these from literal 315-column survivor arrays. The program
independent_all_marker_refund.py independently contracts the 3,5,7 CRT
axes to a 21-column marginal before applying the 43 channel. Both methods
agree on every phase's minimum. A third independent audit uses a literal
multiaxis complement tensor. These are proofs by finite exact enumeration
of a uniform local gate, not claimed global integer probabilities.

## Return to the frozen physical aggregate

Set delta_phi=759/10^9 for even c+d and1285/10^9 for odd c+d. The new
pointwise inverse budget, before evaluating the tail envelope, is

    a_new=K7*[1+V/(ell b)-delta_phi].                   (6a)

It is an upper bound for the same normalized inverse moment as the old
`a_old=K7*[1+V/(ell b)]`. This is the quantity to pass to any subsequent
head or tail calculation; the improvement is not merely a subtraction
from a previously printed final number.

For completeness the frozen rational parameters are

    M=3220063, d0=2268000/M, u=7/4,
    C=271772074279126736580/10^24,
    D=759407019371064967/10^24,
    E=291803558458345998/10^24,
    A=1/(1-E), beta=(C-D)/(1-E),
    K7=5599846886281208898725427468173385767431556053
       /5417061162504744415522843213079608981933593750.

At seed size k, put `m=(k/1575)/d0`, `r=beta/(A m)`. The envelope is

    F(a,r)=E+r/[A(r+u)]*[1+(u-1)/(r+(u-1)/(u a-1))].

Its derivative is exactly

    dF/da = r u (u-1)^2
            /{A(r+u)[u-1+r(u a-1)]^2}.

The prior independently verified range is

    r_min=beta*d0/A <=r<=r_max=r_min/(1095/1575),
    a<=a_max=K7*(1+926977884/10^12).

Consequently a common positive derivative lower bound is

    slope=r_min*u*(u-1)^2
       /{A(r_max+u)[u-1+r_max(u a_max-1)]^2}.

Multiplying (5) by K7 and slope, then rounding the resulting score
decrement down at scale 10^18, gives

    even phase decrement: 149656799/10^18,
    odd phase decrement:  253371525/10^18.              (6)

The original scores were rounded upward at scale 10^15. Thus an original
integer score s is replaced by the certified upper bound
`(1000*s-decrement_ticks)/10^18`. There is no new score rounding cost.

The physical chooser contains exactly M=3220063 addresses per slice. Its
independently reconstructed even-phase winner counts are g_r for each of
the 216 slices; `sum g_r=356478558`. For frozen slice score sum S_r, the
strict upper bound is

    [1000*S_r-149656799*g_r-253371525*(M-g_r)]/(M*10^18).

The program checks the SHA256 hashes of both the frozen #1592 slice sums
and the independently reconstructed 216 physical counts before aggregating.
The resulting ceilings, expressed as probabilities in units 10^-18, are

    global:       224201827084073;
    all/odd:      226886806759915;
    even:         225001625411569.

The worst slices remain 71 and179. In ppm these are respectively
224.201827084073, 226.886806759915 and225.001625411569.

The unchanged #208/#212 Gaussian L2 and closed-zero-event transfer gives
the actual-integer statement: the limsup exception proportion in the
whole half-open window X<n<=2X is strictly below 224.201827084073 ppm;
for every fixed r mod216, its slice limsup is strictly below the displayed
all-slice bound, with the smaller displayed bound for even r. The zero
event is precisely absence of the required integer representation. The
argument does not assert equality of Gaussian multiplicities and Boolean
indicators away from zero. This asymptotic refund alone gives no finite X0.

### Compatibility with the independently proved shifted-head bound

The same pointwise inverse budget a_new is available before the two-point
inverse envelope is applied at a nonzero head threshold. It satisfies
`a_new<=a_old<=a_max`, while the support ceiling u=7/4 and the native seed
mass m are unchanged. Therefore the existing uniform derivative estimate
for the shifted head, which uses only `a<=a_max`, still applies to a_new.
Apply that estimate starting at F(a_new,r), rather than at F(a_old,r).
The physical head coefficients already proved elsewhere may thus be used
with the improved baseline caps in this note. No claim about Boolean
covariance or about local independence is needed for this compatibility.

## Next discriminating calculation

The uniform pairs (2) deliberately discard profile information. Codex can
retain each native profile's certified ell_upper and b_upper, apply the
same 43-target sum (4), and aggregate by the physical winner counts. That
has a clear pass/fail output: exact outward global and slice score sums
against the frozen caps above. It requires no new probabilistic hypothesis.

A second, more expensive refinement is to condition jointly on targets
43 and127. For nested sigma fields F contained in G, convexity proves
`E psi(E[R|G]) >= E psi(E[R|F])`. Thus a correctly constructed joint native
channel cannot reduce this refund. The gain must be computed on the actual
shared exponent channel; multiplication of separate target histograms is
not justified. Neither candidate has been counted as an established
numerical improvement in the theorem above.
