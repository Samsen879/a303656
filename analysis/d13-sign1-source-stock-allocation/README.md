# Original D13 sign-1 candidate-to-stock allocation

This increment concerns the original j=10 key (1,1), with the original
Gaussian anchor namespace and the pinned signed quotient progression
`rowU i = rowFirst + rowStep*i`. Put `e = F*rowU i`, `F = q*p3`.
For a source complement `k*e = originalN` and the original upper physical
cut, Lean proves

```text
rowU i divides stockR1  iff  topBlock*knownP divides k.
```

This is `native_stock_iff_complement_allocation`. The forward and reverse
directions cancel exact factors in
`k*e = (topBlock*knownP)*stockR`. The prior stock data prove
`stockR = F*(p2*stockR1)`. The new argument derives the necessary
`rowU i` coprimality with `p2` solely from the actual signed row and cut.

## What is checked

- The original mixed verifier supplies `p2 = 18989666581892763852612577`
  and the two Pocklington factors `14022781` and `7717664509`.
  `extract_p2.py` reads that archived source by SHA-256 and regenerates
  binary witnesses. Lean proves the reduction rule, checks the two
  factors and their auxiliary certificates, and proves `p2` prime.
  Mutating one recorded power residue is rejected.
- The least nonnegative row index divisible by `p2` is
  `14525762663376535296334466`. Lean checks that the corresponding
  physical point exceeds the original upper cut. The actual first row
  point passes. The constructed point `u = 7210*p2` lies in the physical
  window and is divisible by `p2`, but fails the signed progression
  residue. This control exercises the necessity of the row restriction.
- `native_stock_from_known_part_and_top` takes the archived
  `s = gcd(e,knownP) = 1` condition and `topBlock divides k`
  separately. The native integer identities give `knownP divides k`
  and the two complementary blocks combine. The exact quotient can
  instead be obtained from the supplied original split `d=H*e` and
  axis product `d*t=S`, via `native_stock_from_candidate_split`.
- The optional attachment `original_split_gives_stock_and_floor`
  derives stock divisibility and the inherited floor for the route
  namespace's identical native quotient from that source allocation.
  It loads the previously audited floor proof objects.

The allocation, the eligibility-to-original-row and split implications,
the actual top-block placement when using the separate branch hypotheses,
terminal capture and authentic receipt products remain external. The
stock proof uses exact top-block placement as a divisibility hypothesis.
The elliptic proof for the top block is outside this increment.

## Replay

Use Lean 4.28.0 Std at release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, Bash and Python 3.
Provide the external `D13_fixed_U_mixed_q_order_caps.zip`
(SHA-256 `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`),
the [#2874 stock source](https://github.com/Samsen879/a303656/tree/cc7f149461af4f0df0a2bd2d22b0dbfa1ab82a25/analysis/d13-original-sign1-stock-equivalence),
the [assembled #2908 source](https://github.com/Samsen879/a303656/tree/2e27e525d8c612538aa860e8d8c5173863ef6d22/analysis/d13-revised-six-prime-floors),
and [#2871 Gaussian source](https://github.com/Samsen879/a303656/tree/8533b00733389f06655547bfc8bd6b94253e4cdf/analysis/d13-signed-gaussian-witness-equations).

```bash
bash replay.sh ORDER_CAPS_ZIP STOCK_SOURCE ASSEMBLED_FLOORS GAUSSIAN_SOURCE
```

Every used Lean dependency is checked per-file. The optional fifth
argument to the script is a previously checked #2921 proof build
directory to attach the floor result. It is not needed for the core
16-declaration stock replay.
