# Original sign-1 blockwise prime residues

`D13NativeBlockOrders.native_residues` proves the exact previously
external `D13FactorRoute.NativePrimeResidues` proposition. For each
listed reduced stock block, every prime divisor `p` has
`p % M = 1 % M` for the block's listed order `M`. The checked entries
are the actual original sign-1 data.

| Block | Modulus bits | Exact order |
| --- | ---: | ---: |
| 29 | 1013 | 2448 |
| 30 | 1351 | 2736 |
| 31 | 3635 | 5168 |
| 32 | 3557 | 7344 |
| 33 | 4074 | 8208 |
| 35 | 21879 | 46512 |

## Pinned reconstruction and kernel proof

The order ancestor `verify_192bit_order_factors.py` pins each order,
the previously removed factors, and the coprimality condition
underlying the order. The weighted ancestor records the same removal
table. The later mixed-cap source removes `q*p2*p3` from the six
blocks by gcd. `certify_blocks.py` independently reconstructs those
exact reduced integers from the compact inventory and compares them
with `NativeD13.stock`. It reads the pinned files as data, using only
literal assignments and the known reductions.

The exporter computes `3^M mod block = 1` and, for every prime `ell`
in the complete factorization of `M`, an exact inverse of
`3^(M/ell) - 1` modulo the block. Lean checks each exponent,
square-and-multiply residue, inverse, and the full factorization of
the small order with its multiplicities. The verified
`exact_order_of_stock` theorem then applies to every prime divisor
of the block. The inverse proves the requisite gcd is 1 and keeps
the largest block's kernel computation bounded.

`Fermat.lean` proves the prime modulus congruence by permuting the
nonzero residue list, multiplying and cancelling its product. Hence
`3^(p-1) ≡ 1 mod p` for the prime divisors in these certificates, so
the certified exact order divides `p-1`. This uses no elliptic,
Hasse, or external Fermat premise.

`original_route_with_checked_residues` supplies these residues to the
previous factor-to-route theorem. The original physical cut and
`u ∣ R1`, together with the lower bound on prime factors of `u`,
remain explicit inputs. The archived lower-cutoff script used
progression-product gcd checks. This replay leaves the quoted lower
bound as a source premise and runs none of those computations.
The proof gives primewise orders universally and supplies no
factorization of the six large stock integers. Candidate eligibility,
terminal capture and authentic receipts stay outside this increment.

## Controls and replay

The block-29 control preserves the genuine checked power row and
changes only its inverse to another in-range value. The mutated
inverse fails. The block-30 control retains the full power and the
factor list but omits the reduction at 19. This is rejected.
A small Fermat control tests the role of coprimality.

Use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` and Python 3.9 or later.
Run `bash replay.sh` after extraction. To regenerate all witness
bytes from the pinned archive, use

```bash
bash replay.sh PINNED_ANCESTRY_ZIP
```

`SOURCE-PINS.json` gives the archive and member hashes.
`UPSTREAM.md` pins the reused Lean sources.
Both modes cold-build and audit the new proof declarations.
