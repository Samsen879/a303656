# CORE-X9 · Signed-prefix bound and midpoint tail

The public base is `9c69fcd8a0f6f9f1526a9056943cc17cf2435bdd`.
Write χ₄ for the character modulo 4 and count ordered signed
representations in r₂.

## Pointwise bound

Let w₁,w₂ be positive and congruent to 5 mod 8, with difference
16 mod 32. Use a common cutoff 0 < z ≤ min(√w₁,√w₂).
Write Sᵢ = ∑_{h|wᵢ, h≤z} χ₄(h). For each i let Eᵢ be the
integer set
```
sqrt(w_i) < J < (z + w_i/z)/2
J = 1 (mod 4),    J^2 = w_i + 4 (mod 32).
```
Then
```
r2(w_1) + r2(w_2) >= 8 max(0, S_1 + S_2 - |E_1 union E_2|).
```

**Proof.** The divisor formula folds to eight times the sum over
h ≤ √w because w is nonsquare and χ₄(w/h) = χ₄(h). Each negative
tail divisor h > z has h ≡ k ≡ 3 mod 4, where k = w/h > h.
Set J = (h+k)/2 and D = (k−h)/2. Then J is odd, and the identity
J² − D² = w gives D ≡ 2 mod 4 by reduction mod 8.
Consequently J = h + D ≡ 1 mod 4 and D² ≡ 4 mod 32. The
function (t + w/t)/2 strictly decreases for 0 < t < √w,
giving the two strict endpoints for J. A given J determines at
most one lower factor h, by the quadratic with sum 2J and product w.

For J ≡ 1 mod 4 the square residues of J = 1,5,9,13 mod 16
are 1,25,17,9 mod 32. Adding 8 to J toggles its square by 16,
so the two eligible residue classes are disjoint and coincide
modulo 8. Thus the total negative tail count is bounded by the
union size. Discarding positive tail terms gives the signed
lower bound. Nonnegativity of r₂ allows the maximum with zero. ∎

The actual eligibility test uses each residual's own interval and
residue. Counting a superset in the common mod-8 class also gives
a lower bound after that larger charge. The cutoff hypothesis
ensures each prefix lies inside its folded sum.

## Exact control

For n=11023 and shifts 2, 626 at z=79:

| w | Signed prefix | Eligible J | Negative tail (h,k) | r₂ |
|---:|---:|---|---|---:|
| 11021 | 1 | 105 | (103,107) | 0 |
| 10397 | 2 | empty | empty | 16 |

The charge is 1 and the lower bound is 16, attained by the
representation sum. The replay compares the divisor calculation
with a direct count of square pairs.

## Target-dependent empty tail

Keep shifts 2 and 626. Let x ≥ 1024 be odd and let δ satisfy
0 ≤ δ ≤ x/2 and δ ≡ 4 mod 32. For n=x²+δ+2 put
w₁=n−2, w₂=n−626 and choose z=x−floor(√x), where
x=floor(√(n−2)) is recovered from the target. Both E sets are
empty. Indeed w₂>(x−1)² and z≤x−1. With t=floor(√x)
the upper endpoint for either residual is at most
x + (t²+δ)/(2(x−t)) < x+1, since t²+δ≤3x/2 and
x>4√x. For w₁ even J=x is below √w₁. The only remaining
possibility is J=x for w₂. It is excluded by
w₂+4 ≡ x²−616 ≢ x² mod 32.

In particular δ=y² with y>0, y≡2 mod 4 and 2y²≤x gives an
infinite two-parameter family. Here w₁=x²+y² has at least 16
ordered signed representations, and w₂ has a nonnegative count.
The empty-tail proof forces S₁+S₂≥2. The cutoff saves on the order
of n^(1/4) in divisor height, and its formula does not use y.
The positivity proof uses the explicit norm in this family.
For arbitrary allowed offsets the empty-tail conclusion still
holds, with positivity unresolved.

## Why uncharged fixed prefixes fail

For any fixed z≥1 there are arbitrarily large n for which the
same two shifts have S₁=S₂=1 and r₂(w₁)=r₂(w₂)=0.
Use w₁≡5 mod 32, so w₂=w₁−624≡21 mod 32. For every
odd prime p≤z avoid w₁≡0,624 mod p; at most two residues
are forbidden and p≥3. This leaves 1 as the only divisor in
each prefix. Pick distinct inert primes q₁,q₂>max(z,3) and
impose w₁≡q₁ mod q₁² and w₁≡624+q₂ mod q₂².
The moduli are pairwise coprime. Large lifts have z≤√w₂
and valuation one at each assigned prime, forcing both norm
counts to vanish. Thus positive prefixes alone do not certify
either shift. This obstruction concerns the two tested
residuals and leaves the rest of the A303656 menu unrestricted.

## Replay

```sh
python3 -I analysis/wave4/codex/X09/core-x9/verify.py
```

Six deterministic pair controls, with no target scan.
