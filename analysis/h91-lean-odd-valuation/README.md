# Odd-valuation obstruction for quadratic norms

Lean 4 source increment for Samsen879/a303656 frozen main
21ca85cc4eb2058ea165ceedabeb60425532a54d. It vendors the four core Lean modules
from the previously verified moving-offset bundle, whose ZIP SHA-256 is
6b4b8973f920dec53a13f864ce552428cf68c8ea87bf94e8c68676d2d69cb4dc.
The case study is the first clock at p=199 from
[draft PR #2613](https://github.com/Samsen879/a303656/pull/2613).

## Norm theorem and certificate

For an integer D, suppose p>1 is prime and no integer r satisfies
r² ≡ D (mod p). An exact finite valuation e of an integer N is the pair
of tests p^e ∣ N and p^(e+1) ∤ N. If e is odd, the equation
x² − D y² = N has no rational solutions, hence no integer solutions.
The exactness condition excludes N=0.

OddValuation.lean proves the reduction. Write N = p^(2m+1) k with p ∤ k.
Dividing both coordinates by p^m reduces the target to pk, of valuation
one. The inherited inert theorem clears the coordinate denominators and
proves descent. After clearing them, inertness forces divisibility of both
integer numerators by p. Exact valuation one then forces divisibility of the
common denominator by p. Cancelling p² yields a smaller positive denominator,
which contradicts well-founded descent.

For a rational target represented by n/d, with d nonzero, multiplying both
coordinates by d gives the integral target n*d. The exact exponent of n*d
is the sum of the supplied exact numerator and denominator exponents.
Its parity equals that of their signed difference. The checker accepts
signed or unreduced fractions. Lean proves that changing fraction
presentation preserves the signed valuation. An integer D can also represent
a rational coefficient A = D*s² by scaling the ordinate coordinate.

OddCertificate.check verifies the fraction by cross multiplication,
the two exact exponent tests, and odd parity. OddCertificate.reject
combines accepted data with proofs of p>1, primality, and nonsquareness.
The latter proofs are explicit arguments. For example, the non-H91 case
D=-1, p=3, and target 1/27 uses the certificate (-3,-81,1,4).
A genuine norm with the same coefficient is 2/9 from (1/3,1/3), whose
valuation at p=3 is -2. Replays check false exponents, incorrect target
representations, even parity, and a zero denominator.

## Local clock in #2613

ClockLift.lean mechanizes the first-order quadratic-algebra state formula
modulo p² and the first-order even quartic substitution. It also proves
the conditional next-digit rule at any depth k. If F(t) is congruent to
p^k(a+c*t) modulo p^(k+1) and c*u ≡ 1 modulo p, then p^(k+1) divides F(t)
exactly when t ≡ -u*a modulo p. ClockPower.lean proves that binary
modular powering computes the residues of the exact quadratic powers.

H91Clock199.lean applies those lemmas to j=99 and n = 35101060 + S*t,
S=157081129293072600000. Lean proves that the clock states agree with
the exact Pell powers, that the second coefficient is divisible by 5,
and that d = 31^198. The scaled target obeys

    625*V(t) ≡ 199*(82+178*t) (mod 199²).

Consequently the lift occurs exactly at t ≡ 165 (mod 199). Elsewhere on
the clock the valuation is exactly one, which excludes every rational
offset. At the actual lift address t=165 the residue is 45*199² modulo
199³ and the valuation is exactly two. This is a control for the local
gate. The draft's all-depth lifting, joint CRT density, and earlier gate
and fixed-offset panel checks remain outside this increment.

## Clean replay

The only language dependency is the official Lean 4.28.0 release,
commit 7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. The tested platform was
x86_64 Linux. Linux replay also uses standard shell and checksum tools.
The script hashes the input files, builds the Lean modules in a fresh
temporary directory, runs both sets of controls, and tests a deliberately
false proof request.

    LEAN=/absolute/path/to/lean bash replay.sh

All proofs and finite controls use the Lean kernel. There is no
native-evaluator fact in the replay. The printed axiom audit checks the
generic obstruction, denominator arguments, certificate rejection, and
the clock results. The previously packaged large-prime native fixtures
are absent from this increment.
