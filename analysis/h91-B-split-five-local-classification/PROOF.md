# Split-5 condition for the remaining original H91 B norm test

Retain the exact original reciprocal root field and the B test of
[#3321](https://github.com/Samsen879/a303656/pull/3321). Write H=Q(s),
s²=−11, α=−178+40s and u+1/u=α. For δ=11 or 110 the underlying B
square equation is (1−c/u)/δ=(v+w/u)² with v,w in H. By the quadratic
relation it is equivalent to v²−w²=1/δ and c=−δ(2vw+αw²). Setting
t=v+w≠0 gives the exact equivalent equation

    c = α/2 − (δ(α+2)t² + (α−2)/(δt²))/4.

The converse recovers v,w from the half-sum and half-difference of t
and 1/(δt). The equation is tested at both split primes over 5, with
the same rational c and independent local choices of t.

The two roots 433 and 2692 of s²=−11 modulo 3125 give (depth, leading
unit)=(1,3),(4,2) for α−2. At both places α+2≡4 and α/2≡1 modulo
5. Write δ=5^e a, t=5^k z with z a unit and let (h,b) be the indicated
depth and leading unit. The two nonconstant terms have depths e+2k
and h−e−2k; their leading units are −a z² and −b/(4az²). At a pole
the depths cannot tie because their sum is positive.

For δ=11, e=0 and a=1 mod 5. The h=4 place allows only even pole
depths. At h=1 an even pole must come from the first term and has
unit 1 or 4. At h=4 the second term produces only nonsquare units,
so both places must use the first term. Integral c forces k=0
at h=1; the first term gives c≡1−z², i.e. 0 or 2. Both are also
possible at h=4 with k=0.

For δ=110, e=1 and a=2 mod 5. At h=1 an integral value forces
k=0, giving c≡1−1/z², i.e. 0 or 2. At h=4 an integral value
forces k=0 or 1, and then c≡1. Thus no integral c survives
both. The h=4 place permits only odd pole depths. At h=1 an odd
pole comes from the first term and has unit 2 or 3. At h=4 the
second term produces only square units, so the first term is
also necessary there.

All remaining classes are sufficient locally for this square
equation: for a pole, scale by its power of 5 and choose a
nonzero root for the first-term unit equation. The second
term and α/2 have strictly greater depth; the resulting derivative
modulo 5 is nonzero. For integral δ=11 use k=0 at both places; the
mod-5 equation and derivative are again a simple unit square and
nonzero. Hensel's lemma applies to the scaled Laurent equation
on the unit domain. This sufficiency is local only; it gives
no global B solution, cofactor witness, or integer solution.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -

The straight-line valuation comparison proves the claim for all depths.
The replay checks the exact leading coefficients and finite matched depth
controls independently.
