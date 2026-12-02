# Native A303656 row at 727

This bundle applies the Lean root-fiber truncation tool to the fixed native row from [draft #2671](https://github.com/Samsen879/a303656/pull/2671). It uses the published row `j = 99`, `n = 581 + 550341792*k`, at draft head `316f0e4eb5443ab9b32cf3f19d9f6ee527dd1540` over frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`.

## Native certificate

`Native727.lean` defines the native integers by `a + 5b*sqrt(10) = gamma^99 * beta^n`, with the original `gamma` and `beta`. It identifies `d = a^2 - 250*b^2 = 31^198` and uses the actual target `V = 100*b^4 + 36*d*b^2 + 5*d^2`. For the Taylor certificate it proves that the quartic in the second raw coordinate is exactly `25*V`. The factor 25 is a 727-adic unit, so divisibility and exact valuations transfer.

The kernel checks the modular stride `beta^550341792 ≡ (1, 668*727) mod 727^2` and the slope 50 modulo 727 for `25*V` with inverse 538. The first two lift digits are 21 and 169. The resulting native quotient root classes are `k ≡ 21 mod 727` at valuation at least two and `k ≡ 122884 mod 727^2` at valuation at least three. At the first three relevant addresses the normalized residues of `Q=V/d^2` are

| k | Native n | Modulus | Q residue |
|---:|---:|---:|---:|
| 0 | 581 | 727^2 | 249*727 |
| 21 | 11557178213 | 727^3 | 446*727^2 |
| 122884 | 67628200768709 | 727^4 | 294*727^3 |

The first two checks match the published controls. The third certifies exact valuation three at the canonical cap. The Lean residue statement clears the unit denominator `d^2`. Modular powering is connected to the exact native integers by a kernel theorem, so the replay avoids materializing the full Pell integers at these exponents.

## Finite theorem and scope

`Native727Counts.lean` proves that every complete half-open window of 528529 stride indices has 527802 exact valuation-one addresses, 726 exact valuation-two addresses, and one address with valuation at least three. The full odd count on the canonical first block `[0,528529)` is exactly 527803 because its cap address has valuation three. The executable mask for that count is proved equivalent to the true odd-valuation predicate on the canonical block.

For any finite `[start,start+len)`, `nativeTolerance` applies the root-fiber tool to the true native odd gate. It gives the exact valuation-one count with endpoint corrections plus an error bounded by the exact count of cap addresses in that window. The two explicit endpoint terms at residue `u = endpoint mod 528529` are

```text
lower remainder = u - (u / 727 + [21 < u % 727])
cap remainder   = [122884 < u]
```

The bracket denotes 1 if its condition holds and 0 otherwise. At endpoints 122884 and 122885 the true prefix counts are 122715 and 122716. The truncated prefix count at 122885 is still 122715.

This is one fixed row at bounded digit depth. It establishes neither the true odd count on other complete blocks nor any natural sequence density. The finite cap tolerance applies to all windows of this row. The 223/727 paired-clock count and other sieve gates are outside this replay.

## Replay

Run `LEAN=/path/to/lean ./replay.sh` with Lean 4.28.0 Std, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. Leave `LEAN` unset when this version is on PATH. The script checks hashes, rebuilds from source in an empty temporary directory, audits theorem dependencies, and enumerates the executable masks independently of the closed count proof.
