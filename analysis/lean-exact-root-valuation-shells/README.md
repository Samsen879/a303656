# Finite valuation shells in a root fiber

This standalone Lean 4.28.0 Std increment counts exact positive valuation shells inside a single root fiber. It uses the existing `ClockTower` and `ClockLift` proofs.

## Statement

For an integer-valued clock `F`, a radix `p > 1`, base exponent offset `s`, and a canonical depth-`e` root `r`, the fiber is `F(r + p^e * k)` in the quotient coordinate `k`. The base class says `p^(s+e)` divides `F(t)` exactly when `t % p^e = r`. Suppose that through depth `e+D` each higher divisibility threshold has one canonical root class.

- `restrictToFiber` proves the inherited child congruence in quotient coordinates. The depth-`e+i` child root `u` restricts to the unique residue `u / p^e` modulo `p^i`. Its compatibility with `r` follows from divisibility of powers.
- `finiteRootFiberShells` gives exact counts in every half-open quotient window `[start,start+p^D)`. For `0 ≤ i < D`, exactly `(p-1) * p^(D-i-1)` indices have exact exponent `s+e+i`. Exactly one index reaches the cap `p^(s+e+D)`. The positive shells use `s+e > 0`.
- `finiteRootFiberShellsFromTaylor` derives these hypotheses directly from the existing `TaylorThrough` certificate, an invertible slope modulo `p`, and divisibility at index zero. It requires `e+D > 0` and uses only Taylor rows with index below `e+D`.
- `countMod_prefix`, `shellPrefix`, and `shellWindowExact` also give exact counts in partial windows. For a canonical residue `a < m`, the prefix count in `[0,n)` is `n / m + [a < n % m]`, where the bracket is 1 when true and 0 otherwise.

An exact exponent `v` means divisibility by `p^v` and failure of divisibility by `p^(v+1)`. This agrees with the ordinary p-adic valuation for prime `p` and nonzero values. The cap is a divisibility count and can include zero. The theorem applies to finite windows, including shifted starts. Infinite-grid limits and natural densities are outside its scope.

## Controls

For `F(n) = n-26` at `p=3`, the root fiber is `n=2+3k`. The Taylor certificate yields shell counts 6 and 2 and cap count 1 in every nine-address window.

- The cap index is 8. The prefix `[0,8)` has cap count 0, while `[0,9)` has cap count 1.
- Extending `[0,9)` to `[0,10)` makes the first shell count 7. Dropping the lower endpoint to give `[1,9)` makes it 5. The full shifted window `[1,10)` gives 6.
- Replacing `n-26` by `n+1` leaves all root data through the cap unchanged and changes the terminal value from 0 to 27. Only the second has exact exponent three at that address.

## Replay

Use Lean 4.28.0, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. Run `./replay.sh` with that Lean on PATH or set `LEAN=/path/to/lean`. The script verifies the source hashes, builds in an empty temporary directory, audits the kernel dependencies, and runs the executable controls separately. The endpoint test proofs use kernel reduction.
