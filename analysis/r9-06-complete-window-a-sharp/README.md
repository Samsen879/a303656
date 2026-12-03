# R9-06 A-sharp whole-window certificate

Let \(\mathcal E\) be the integers \(n>1\) with no representation
\(n=a^2+b^2+3^u+5^v\) for nonnegative integers \(a,b,u,v\). With the frozen
physical head, low-history moments, raw/diagonal bounds, weighted AP
input, and signed test-tail theorem listed in [PINS.json](PINS.json), the
A-sharp transfer proves
\[
\frac{\#(\mathcal E\cap(X,2X])}{\lfloor2X\rfloor-\lfloor X\rfloor}
 <\frac{224254626443762}{10^{18}}
 \qquad\text{for every real }X\ge 2^{71682264820174295}.
\]
This is a global window bound of **224.254626443762 ppm**. The proof
uses the complete moduli and both shifted physical endpoints for the
original ordered exponent labels, including the two labels at shift 28.

## Offline replay

Run from this directory with Python 3.10 or later.

```sh
python3 -I -B replay.py
```

This checks the manifest, rebuilds all 7,200 selector boxes and 180
Walsh energy rows, verifies the endpoint and length guards, rebuilds
all 62 signed bands and 63 tail constraints from the small initial
histogram, recomputes the head aggregate and both signed payments, and
rounds the seven-charge total once. It uses only the standard library
and creates no files. The compact inputs are literal arithmetic data
in JSON. No checkout, network request, or full historical replay is
needed.

Use `--details` for a deterministic JSON receipt with all seven unrounded
rational fees. Use `--cold` with a C++17 compiler named `g++` to regenerate
the initial histogram from all 41,071 inert primes up to \(2^{20}\).
That mode builds in a temporary directory inside this package and
compares every bin. At 216 slices the head replay is an aggregate
check. The per-seed 695,533,608-address certificate, weighted AP
theorem, raw bounds, and original test-tail proof are inherited at the
immutable links in [PINS.json](PINS.json).
[Proof of the transfer](PROOF.md) · [Endpoint proof](ENDPOINT.md) ·
[Expected replay](EXPECTED.txt) · [Exact receipt](RECEIPT.json)

## Comparison

| Point | Binary exponent of the real onset | Strict cap numerator at \(10^{18}\) |
|---|---:|---:|
| R8 A | \((2487/2500)2^{56}\) | 224254633187828 |
| R9 A-sharp | \(71682264820174295\) | **224254626443762** |
| R8 B | \((7/30)2^{77}\) | 224201500981391 |

A-sharp moves A's onset earlier and lowers its numerator by 6,744,066.
B retains a smaller cap at a later onset.
[Pinned B certificate](https://github.com/Samsen879/a303656/blob/337cbdaaecc50d16d571f14977f977f8d46f3803/analysis/r8-06-complete-window-seven-thirtieths/README.md)

The historical #367 limiting statement is a separate index entry. This
draft establishes a finite global window bound. Pointwise representation
and existence of a natural density remain open here.
