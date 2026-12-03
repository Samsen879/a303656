# Original H91 B test: dyadic exclusion of δ=110 and a surviving genus-one model

Use the original reciprocal norm branches of [#3321](https://github.com/Samsen879/a303656/pull/3321) and the complementary split-5 conditions of [#3326](https://github.com/Samsen879/a303656/pull/3326). Put H=Q(s), s²=−11, α=−178+40s, A₀=α+2, B₀=α−2. Let V=R+Ss be the *signed* descended norm root with V²=c²−αc+1. The actual B₊ trace test has square x on the earlier elliptic curve.

## Retaining the original plus sign

Set θ=(α−2c+2V)/A₀. Then the original B₊ test is θ∈δ H×². Indeed, write a square root of (1−c/u)/δ as v+w/u. Comparing the two coefficients gives δ(v²−w²)=1 and c=−δ(2vw+αw²), and its norm equals V/δ if the original plus sign is selected. Expanding gives θ=δ(v+w)². Conversely, if θ=δt², solve v+w=t, v−w=1/(δt). The quadratic relation

    A₀ θ² + (4c−2α) θ + B₀ = 0

then gives the same c from these v,w, and the defining identity for θ selects their norm as V/δ, not −V/δ. Both square-root comparison maps are exact on the ordinary reciprocal branch.

## Dyadic obstruction, including both tails

Use the inert 2-adic field H₂ with integral basis (1,ω), ω=(1+s)/2.
In this basis A₀/8=(-27,10), B₀/4=(-55,20), and α/2=(-109,40).
If k=v₂(θ), the three terms of 4c=2α−A₀θ−B₀/θ have depths 2,
3+k, and 2−k. In either tail k≤−4 or k≥3, one of the last two
terms is strictly dominant with gap at least 3. For rational c the
normalized unit in that term must be a rational unit times a square
modulo 8. Neither A₀/8 nor B₀/4 belongs to that finite set, as replayed
in the integral basis. This excludes both tails uniformly.

In the six middle valuation ranges, put θ=2^k t. The unit t must be
the odd part of δ times a unit square. Normalize 4c by the minimum
of the three term depths. Its coefficient of ω must vanish modulo 8.
For δ=110, the parity forces k=−3,−1,1 in the middle and each fails.
Thus this entire remaining original norm branch is locally impossible.
For δ=11, the middle even k are −2,0,2, and only k=0 survives. There
the normalized expression is c itself, and c≡2 or 6 modulo 8.
Conversely if c≡2 mod 4, divide the quadratic by 4. Its linear
coefficient is a unit, its quadratic coefficient is even, and the
unit root modulo 2 lifts uniquely. The finite replay shows its value
modulo 8 is 11 times a unit square for both such classes. A unit in
this unramified dyadic field that is a square modulo 8 is a square
by Hensel with derivative valuation 1. This converse concerns the
local quadratic only.

## Surviving δ=11 curve and exact rational square test

Write θ=X+Ys and m=√N(θ)>0; m is rational whenever θ∈11H×². Rationality
of c in the quadratic gives

    A X + B Y = 20 m²,     X² + 11Y² = m²,
    A = 10(m²+1), B = 45−44m².

Expand 11(AX+BY)²+(BX−11AY)²=(11A²+B²)(X²+11Y²). With
mw=BX−11AY this yields

    w² = 3036 m⁴ − 6160 m² + 3125.

Conversely the two displayed linear constraints recover X,Y uniquely
from (m,w), since 11A²+B²>0. They recover the line and ellipse and hence
rational c. The remaining square test is exactly (X+m)/22 a nonzero
rational square. To see this, if θ/11=(r+vs)², then
r²+11v²=m/11 and r²=(X+m)/22. Conversely r≠0 fixes v=Y/(22r) and
the ellipse gives the required real coefficient. The excluded case
X=−m,Y=0 would violate the displayed line since A>0 and m>0.
The legitimate original points still must meet ordinary reciprocal
scope, original sign and elliptic square-class conditions. In
particular the genus-one curve alone is not a solution certificate.

    sha256sum -c SHA256SUMS.txt
    set -euo pipefail
    python3 -I -B verify.py | cmp ROOT_REPLAY.txt -

The replay checks both dyadic tails, every middle valuation and residue
class, and the exact elimination identity. No global δ=11 solution or
original frozen integer witness follows.
