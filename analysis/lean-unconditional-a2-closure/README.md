# Elementary closure of the a=2 split-label slice

This Lean 4.28.0 Std delta proves the remaining a=2 branch of #3560
using the exact residual from #3584. The frozen repository baseline is
21ca85cc4eb2058ea165ceedabeb60425532a54d. SOURCE_PINS.txt binds the exact
research sources and both prior source archives.

EvenA2Closure3560.a2_after_two proves that, for every natural b>2
and signed integer r, s=3²+5^b cannot satisfy
r²=15(s−4)(s−32). The full a=2 slice subject to s>32 therefore has
only b=2 and s=34. The a=3 and b=2 slice proofs are outside this delta.
No primality, primitive-divisor or ideal-factorization assumption enters
the Lean theorem.

## Reduction and sign tests

The checked #3584 implication supplies 5^b−23=2v². A modulo-16
certificate forces b≡2 mod 4 directly from that equation. Write b=4t+2
and θ²=−46. The norm of (2v,±1) is 50·625^t, and one sign
puts the pair on the line 2x+21y≡0 mod 5. The complementary factor
2x−21y is prime to 5 because y is. The product of the two linear
factors is 4(x²+46y²)−625y². Exact prime-power cancellation in Lean
then checks divisibility of both conjugate-product numerators by 625.

Divide by γ=−21+2θ to lower the norm by 625. Both the line and
y prime to 5 are preserved. The oriented norm-50 states are (2,1)
and (−2,−1). Induction identifies the signed coefficient with the
pinned odd-index recurrence having initial values 1,−17 and
coefficients −42,−625.

For a coefficient equal to +1, reduction modulo 4 forces an even
index. The reusable dyadic theorem applies because
γ²=(257,−84) has real coefficient 1+16·16 and θ coefficient 4·(−21).
For a putative nonzero even return, factor the exponent as 2s·w
with s a power of two and w odd. Squaring and multiplication give
a pair (1+16sA,4sB) with B odd. Acting on (2,1) changes its second
coordinate by 8s(2A+B), which is nonzero. Thus +1 occurs only at
index zero.

The negative sign is different in this field. At index one the
coefficient is −17, which agrees with −1 modulo 4. The exact
ordered orbit modulo 13 returns at step 7. Its second-coordinate
residues are 1,9,11,10,11,9,1, so −1 never occurs at any index.
At step 6 the second coordinate has returned but the ordered
state is (11,1), providing a false-scalar-period control.

The division control (134,17) gives the exact quotient (−2,−1).
The opposite (134,−17) has the same norm and fails divisibility
for this orientation. The retained original root −30 at b=2 is
checked independently.

## Cold replay

With Lean 4.28.0 installed, run this from the unpacked delta:

```sh
bash replay.sh A303656LeanPellHighBridge3558.zip A303656LeanLowSlices3559_3560.zip
```

The arguments may instead be unpacked dependency directories.
The entry point verifies input hashes and compiles all sources in a
fresh temporary directory. Set LEAN_BIN for a direct installation.
The tested Linux x86-64 release commit is
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. The declaration-level
axiom audit contains only propext, Classical.choice and Quot.sound.
