# Primewise exact order from a stock-block certificate

For a natural base `a`, a block modulus `m > 1`, and a positive proposed
order `k`, the checker verifies the following finite data.

- The supplied prime factors, with multiplicity, multiply to `k`.
  Primality of each supplied factor of `k` is verified by a bounded
  trial-divisor check.
- The modular power `a^k` has residue 1 modulo `m`.
- For every supplied prime `q`, the gcd of `a^(k/q)-1` and `m` is 1.

`checked_factorization_support` proves the list contains every prime
divisor of `k`. `exact_order_of_stock` also supports the direct
proposition with all the prime reductions supplied as hypotheses.
For each prime `p` dividing `m`, `checkStockCertificate_sound` proves
`ExactOrder a p k`, meaning `k > 0` and, for every natural exponent
`n`, `a^n % p = 1` iff `k ∣ n`.

The proof uses the least positive period `d` modulo `p`. Reducing the
exponent modulo `d` proves `d ∣ k`. If `d < k`, a prime factor of
`k/d` gives a reduction `k/q` that is still a multiple of `d`.
Its power is 1 modulo `p`, so `p` divides the corresponding difference
and contradicts the gcd test.

The checker uses `(powMod a n m + (m-1)) % m` for the reduced difference.
Lean proves its gcd equals the gcd of the unreduced difference once the
power is positive. An accepted positive period forces `a > 0`.
This normalization wraps a zero power residue to `m-1`.

The executable modular power reuses the exact modular fold over repeated
copies of the base, taking a linear number of modular multiplications in
the exponent. The prime-factor input concerns the exponent `k`. The
symbolic implication leaves the prime divisors of `m` quantified, so
the checker has no block factorization step.

## Exact controls

- For `m = 91 = 7*13` and `a = 17`, the checked list `[2,3]`
  gives exact order 6 at both 7 and 13.
- At the false order 12, the power and the lone `q=3` gcd test pass.
  The checker rejects the incomplete list `[3]`. The complete list
  `[2,2,3]` exposes the missing `q=2` gcd of 91 and also fails.
- A power residue of zero modulo 91 wraps to 90. Truncated subtraction
  gives zero and the wrong gcd.
- Order 1 with the empty factorization passes for base 1. Exponent
  zero and modulus 1 are outside the executable certificate domain.

The controls use small synthetic inputs. The original D13 stock block data,
primality of its factors, and its actual congruence certificates were left
external to this replay. `ModularFold.lean` comes unchanged from
`D13-modular-receipt-fold.zip`, SHA-256
`9eb94b52a11b8c25ecaafc33fdbba2e2490c94373e9c94fe2687335ce36dc65f`.

## Cold replay

From the extracted directory, use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh
```

The pinned Elan toolchain also works without setting `LEAN`. The script
checks source hashes, compiles in a fresh directory, audits 27 declarations,
and runs the controls.
