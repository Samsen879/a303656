# Elementary closure of the b=2 split-label slice

This Lean 4.28.0 Std delta proves the even-a residual from #3560
and combines it with the previously proved odd-a branch.
EvenB2Closure3560.b2_iff proves that, for any natural a with
s=3^a+25>32, an integer r satisfies r²=15(s−4)(s−32) if and only
if a is 2, 3 or 6. These give s=34,52,754. The proof uses no
primitive-divisor or ideal-factorization assumption. The a=2 and a=3
slices with b>2 remain outside this delta.

## Exact oriented division

LowSquareClasses supplies a≡2 mod 4 and 3^a−7=2v² in the even-a
branch. Write a=4t+2 and θ²=−14. The pair (2v,±1) has norm
18·81^t. One sign satisfies 2x+5y≡0 mod 3. With y prime to 3,
the other factor 2x−5y is prime to 3. Their product is
4(x²+14y²)−81y², so cancellation through powers of 3 gives
81 dividing 2x+5y when t>0. Both coordinates of the product
with the conjugate of γ=−5+2θ are then divisible by 81.

The checked division by γ lowers the norm by 81 and preserves
the oriented line and y prime to 3. At norm 18 the oriented
states are (2,1) and (−2,−1). Induction therefore expresses the
given pair as a signed iterate of γ starting at (2,1).
The signed θ coefficient matches the exact #3560 recurrence
with initial terms 1,−1 and coefficients −10,−81, at all indices.
Its index t corresponds to the published odd index k=2t+1.

## Why a unit coefficient cannot return

Modulo 4 the coefficient is 1 for even t and −1 for odd t.
Thus for an exact unit hit the reference index is r=0 or r=1
with the appropriate sign. If t differs, write t−r=2s·w, with
s a power of 2 and w odd. Exact squaring and multiplication
preserve the following shape for γ^(2s·w): its real coordinate
is 1+16sA and its θ coordinate is 4sB with B odd. The base is
γ²=(−31,−20).

Multiplying by the reference states (2,1) and (−38,−1) changes
the coefficient by 8s(2A+B) or −8s(2A+19B), respectively.
Each parenthesis is odd, so neither change is zero. This proves
the unbounded unit-index result directly. No finite cutoff or
finite-height search enters the proof.

Controls include (38,1) dividing exactly to (−2,−1), the wrong
orientation (38,−1) with the same norm failing divisibility by 81,
the first two multiplier squares, signed positive roots, and
rejection of a=10.

## Cold replay

With official Lean 4.28.0 installed, run from the extracted delta:

```sh
bash replay.sh /path/to/A303656LeanPellHighBridge3558.zip /path/to/A303656LeanLowSlices3559_3560.zip
```

Extracted dependency directories also work. Set LEAN_BIN to use
a directly installed Lean executable. The replay validates exact
dependency bytes and builds every module from source in an empty
temporary directory. The Linux x86-64 release commit used was
7e01a1bf5c70fc6167d49c345d3bf80596e9a79b. The logged declarations
use at most propext, Classical.choice and Quot.sound. SOURCE_PINS.txt
records the fixed #3580 modules, #3560 and both dependency archives.
