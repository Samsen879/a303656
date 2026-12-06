# Common-stock guard and exact recovery

This Std-only Lean 4.28.0 extension formalizes the common-prime guard of
Q6c §8. The source note is `A303656_Q6c_research.md`, SHA-256
`ed1e1d1da3e0894110b865b90d6621c6dc7087389b69d736f6b910fb2574f220`.
The two dependencies are exact source copies from the previous
`Q6cSignedStock-Std.zip`, SHA-256
`a4bb0ad72f67d85964c56e9c91924755f554fb23af4339675879379cf99ab8f4`.

## Checked implications

For nonzero d, positive H, d*t = H*N, gcd(H,N) = 1, and gcd(k,H) = 1, set
T = t-k*d and c = gcd(gcd(d,t),H). Then:

- `trace_gcd_stock_of_stock_unit` proves gcd(T²,H) = c².
  For the full-product unit case the primitive reduced pair gives
  gcd(T²,d*t) = gcd(d,t)². For the stock-only unit case, CRT picks a
  coefficient congruent to k modulo H and to one modulo N. This
  preserves the stock trace gcd and makes the coefficient a unit on d*t.
- `support_guard` proves that any divisor of c divides d, t and H, and
  conversely. `power_guard` gives the exact cuts for every exponent e,
  including zero: p^e divides c iff p^e divides T and p^(2e) divides H.
  In valuation language this gives min(v_p(T), floor(v_p(H)/2)) at every
  prime, with the power formulation also handling T = 0.
- `peel_from_guard` proves c is positive, d and t are multiples of c,
  H is a multiple of c², and the divided trace is a unit on H/c².
  Common prime support and the normalization unit are consequences.
- `bounded_recovery` calls the prior residual checker and exact
  factor reconstruction before applying the new guard.
  `bounded_stock_lift` accepts a proposed peel and normalized
  modular residual precisions P,Q. It also requires a genuine
  two-sided residual bound W < lcm(P,Q), positivity, the literal
  26/2 divisibilities, the stock and product scales, and the checked
  normalized trace unit. It returns a positive raw pair with the exact
  trace, endpoint, product, and the proposed peel as its common stock gcd.

The native coefficient is k = 13. The generic theorem needs that
coefficient to be a unit only on H. Native provenance for H and N,
the original physical bounds, the A-side, and the original two-square
conditions remain external. The archived numerical bundle was not run.

## Independent controls

Take H = 1375 = 5³·11, N = 8181, and d,t = 675,16665. The raw
5-exponents are 2 and 1. The full common gcd is 15, the common stock gcd
is 5, and the raw trace is 7890. The checker derives the normalized
trace unit and recovers the exact raw pair from normalized T = 1578,
V = 5088, and S = 449955. In the original toy window the CRT lifts are
2063 and 5088, and the plus branch keeps only 5088.

The widened window also contains 2128638. It passes the stock,
strong, shallow, and literal 26/2 gates. Its residual 4531073847300
is divisible by 245025 and lies outside the strict absolute error
bound. Its integer inverse cannot have the required product.

Separate controls fail the gcd guard when the stock/complement overlap
and when the coefficient shares a prime with the stock. A positive
control allows the coefficient to share a prime with the complement.

## Replay

With Lean 4.28.0 on PATH, run `sh replay.sh`. An elan installation can use
the included toolchain marker. The script verifies every source hash,
rebuilds in a fresh directory, and audits 19 new declarations plus the
imported audits. Closed numerical controls use kernel `decide`.
