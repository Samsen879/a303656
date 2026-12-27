# CORE-X10 · A growing empty-tail family with zero signed head

Base: `9c69fcd8a0f6f9f1526a9056943cc17cf2435bdd`.
The midpoint rule comes from
[#3841](https://github.com/Samsen879/a303656/pull/3841) at
`0fbfc669b1bee365aa2083247608b01739a4551c`.
Its deterministic replay gives the stated lower bound 16 for
n = 11023, shifts 2 and 626, and cutoff 79.

For odd w ≡ 5 mod 8 write H(w,z) for the sum of χ₄(h) over h|w,
h≤z. With z≤√w, the exact fold gives r₂(w)=8H(w,√w).
Define E(w,z) as the integers J in (√w,(z+w/z)/2) satisfying
J≡1 mod 4 and J²≡w+4 mod 32. Every omitted negative divisor
injects into E. Every omitted positive divisor also maps to an
integer in the same open interval, but may have a different residue.

## Theorem 1. An exact obstruction at the fourth-root scale

For every odd x≥1024 with x≡1 mod 9 and x≡2 mod 5 put

    n = x²+24,    z = x−floor(√x),
    M(x) = {(c,d): c≥5, c≡1 mod 4, d≥12, d≡0 mod 12,
                    3^c+5^d≤x/2}.

For every (c,d) in M(x), w=n−3^c−5^d satisfies

    w ≡ 5 mod 8,  v₃(w)=1,  5|w,  E(w,z)=∅,  H(w,z)=0.

The number of distinct shifts is at least the number of distinct
d≥12 divisible by 12 with 5^d≤x/2−243, by taking c=5.
This grows at least logarithmically with x. The number of exponent
pairs is of order (log x)², by separately bounding each power by
x/4 for a lower bound and x/2 for an upper bound. The integer
conditions on x allow infinitely many targets by CRT.

**Proof.** The shift s lies in {4,20} modulo 32 because 3^c is
3 modulo 16 and 5^d is 1 modulo 16. Modulo 9 the residual is
1+24−0−1≡6. Modulo 5 it is 4+24−3−0≡0. The factor 3 gives
a sign-reversing involution on all divisors, so the exact fold is zero.

Write t=floor(√x). The shift cap gives w>(x−1)²≥z², and

    (z+w/z)/2 = x + (t²+24−s)/(2(x−t)) < x+1.

The last inequality follows from s≥2 and x+24<2(x−√x) for
x≥1024. Thus J=x is the only possible integer in the open interval.
It fails the negative midpoint congruence because w+4−x²=28−s
is 8 or 24 modulo 32. Hence the omitted tail has no negative
divisors. Since H(w,√w)=0, this gives H(w,z)≤0.

For equality, exclude positive tail divisors as well. If h and
k=w/h both equal 1 modulo 4, then D=(k−h)/2 is 2 modulo 4
because w≡5 mod 8. Therefore D²≡4 mod 32 and the midpoint
again satisfies J²≡w+4 mod 32. The only possible J fails this
congruence for either sign. Thus the tail is actually empty. ∎

In particular 1 and 5 both lie in each signed head for every
nonempty menu. Arbitrarily many prescribed positive powers can
also lie there. Fix A≥1. Choose e≥max(12,A) divisible by 12
and restrict d≥e in the same residue class modulo 12. Restrict
c≥5 to c≡5 modulo 4·5^(A−1). Then 3^c≡3^5 modulo 5^A
by Euler's theorem. Lift x≡2 mod 5 to a root of
x²≡3^5−24 modulo 5^A, using the invertible derivative 2x
at each step. Combine this class with oddness and x≡1 mod 9
by CRT. For sufficiently large such x every residual has
1,5,...,5^A in its head and the head remains zero. The restricted
menu still has order (log x)² exponent pairs for fixed A.

## Theorem 2. A uniform limitation of raw midpoint charges

Fix 0<ε<1/4. For all sufficiently large n, choose any nonempty
set of actual distinct shifts with residuals n/2≤w≤n and
w≡5 mod 8. Give each residual any cutoff
0<z≤√w−w^(1/4+ε). Then

    Σ H(w,z) − |union E(w,z)| < 0.

The union is used here even when its untagged cardinality would
undercount the required charge. Any charge at least as large
as this union also gives a nonpositive score.

**Proof.** The midpoint interval has length
(√w−z)²/(2z)≥w^(2ε)/2. The midpoint congruences select one
class modulo 16, so each such interval contains at least
w^(2ε)/32−1 eligible integers. In contrast
H(w,z)≤τ(w)≤Cε w^ε. To see the divisor bound, for
p≥2^(1/ε) use a+1≤2^a≤p^(aε), and multiply by the
finite product of suprema of (a+1)/p^(aε) at smaller primes.
There are at most (1+log₃ n)(1+log₅ n) physical exponent
pairs. Thus the total head is Oε(n^ε log² n) whereas even a
single eligible interval contributes Ωε(n^(2ε)). ∎

## Exact replacement and remaining gap

Retain the sign of the opposite member of each small-prime pair.
For w=p^e u with p≡3 mod 4 and p∤u,

    H(w,z) = Σ_{j=0}^e (−1)^j H(u,z/p^j).

In particular for e=1 this is exactly the signed divisor sum on
z/p<h≤z in u. For full representation counts the same grouping
in the unrestricted divisor formula kills odd e and removes
even e, so each known even inert prime power can be stripped
before forming any midpoint interval. Stripping does not certify
positivity when unknown inert factors remain.

For the remaining residuals an exact pointwise hyperbola test is
to keep only eligible J for which J²−w is a square, and recover
h=J−√(J²−w). For w≡5 mod 8 and eligible J, a square
discriminant gives D≡2 mod 4 and h≡3 mod 4, and the open
interval forces z<h<√w. This is exactly the missing negative
charge. Positive charges are recovered by the same square test
using J≡3 mod 4 and J²≡w+4 mod 32, and using both signs
makes the test exact. The interval remains bounded at
√w−z=O(w^(1/4)). These tests permit shift selection and
signed accounting at a fixed n. The remaining obligation is
to show that some physical shift survives the inert-prime
obstructions and has positive exact score for each n.
The obstructed family selects only part of the full physical menu.

Run the exact controls from this directory with
`python3 -I verify.py`. They include an adverse control for a
negative divisor, one positive divisor, and two fixed CRT targets.
