# Complete split-label square classification above 32

This source bundle proves the signed split-label classification in
Lean 4.28.0 Std. For natural exponents a,b and
s=3^a+5^b>32, there exists an integer r with
r²=15(s−4)(s−32) exactly at (a,b)=(2,2),(3,2),(6,2).
The shifts are 34,52,754 and the signed roots are
±30, ±120, ±2850, respectively.

SplitLabels3563.exponent_classification, value_classification and
signed_classification expose the three forms of the theorem.
The strict s>32 premise is explicit in all three. The bundle includes a
boundary control at (a,b)=(3,1), where s=32 and r=0 passes the square
test. The theorem concerns the split-label square condition.

## The last a=3 slice

The pinned #3584 reduction gives even b≥2 and v²+1=5^(b−1).
Write b−1=2t+1. Orient the signed pair (v,±1) so that
4x−3y≡0 mod 5. Since y is prime to 5, the complementary factor
4x+3y is prime to 5. Their product is 16(x²+y²)−25y².
Exact prime-power cancellation establishes the divisibility of both
numerators for division by γ=3+4i. This reduces the norm from
5·25^(t+1) to 5·25^t and preserves the line, primitivity of y
at 5, and evenness of x. The two oriented norm-5 states are
(2,1) and (−2,−1).

The signed residual therefore requires a coefficient of ±1 in the
orbit of (2,1) under multiplication by γ. Modulo 4, coefficient +1
requires an even index. The square γ²=(−7,24) has the shape
(1+8sA,8sB), with s=1 and A odd. Squaring doubles the scale s,
and an odd number of factors at a fixed scale retains odd A.
At a hypothetical nonzero even return the coefficient change is
8s(A+2B), which is nonzero. For the other sign the complete ordered
orbit modulo 13 has six states with coefficient residues
1,11,2,10,10,5. It excludes −1 at every index.

The controls reject incorrectly oriented Gaussian division at (2,−11)
while accepting (2,11). The modulo-13 scalar read repeats at the
ordered pairs (8,10) and (10,10), making a one-step scalar-only return
invalid as a period check. A3Closure3560.a3_after_two excludes every
b>2 at a=3 from the original signed square condition.

## Composition and pins

The final theorem combines the last slice with high exponents (#3580),
the elementary low slices and residuals (#3584), b=2 (#3589), and a=2
(#3591). The high-exponent bridge imports the chart modules from #3568,
#3573 and #3574. The original targets are pinned to #3560
(58e6718cf266d75118f9d5afcbb27f0774f75fa9) and #3563
(4aa5f66b167ed03eefc2000f4f4ecaa66a6d4e60), with frozen project main
21ca85cc4eb2058ea165ceedabeb60425532a54d.

All 17 files in deps/ are byte-identical to their immutable GitHub sources.
The four top-level Lean files are the new source delta.
SOURCE_PINS.txt identifies every imported source and its SHA-256 digest.
No primitive-divisor, Gaussian UFD, or ideal-factorization theorem is
assumed by the final Lean declarations.

## Cold replay

From the extracted bundle, with official Lean 4.28.0 installed:

```sh
bash replay.sh
```

Set LEAN_BIN if using a direct Lean installation. The replay validates
all source bytes, recompiles all modules in a fresh temporary directory
and compares the checked declaration-level axiom log. The tested
Linux x86-64 release commit is
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. The audit lists only
propext, Classical.choice and Quot.sound.
