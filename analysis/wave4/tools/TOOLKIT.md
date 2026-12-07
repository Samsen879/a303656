# Fibrekit · X00 Part 1

## Definitions

The notation follows [dossier §2.1](../_seed/01_PROBLEM_DOSSIER.md).

- An inert prime satisfies `p > 3` and `p ≡ 3 mod 4`, so `v₂(p − 1) = 1`.
- `h3 = ord_p 9 = oddpart(ord_p 3)` and `h5 = ord_p 25 = oddpart(ord_p 5)` are odd divisors of `(p − 1)/2`. Put `H = max(h3, h5)`. The support consists of the primes dividing `h3 h5`. The round index is the largest prime in the support. The top prime power is the maximum of the exact prime powers in the two individual factorizations.
- For `c = (c1, c2) ∈ {0,1}²`, write `α = c1 + 2a` and `β = c2 + 2b`. The fibre `F_p^c(z)` contains the pairs in `Z/h3 × Z/h5` satisfying `3^c1 9^a + 5^c2 25^b ≡ z mod p`. It extends periodically to the integer lattice. The fibres partition the quotient. Each row and each column has at most one point for a fixed target.
- The weight is `max_z |F_p^c(z)| / (h3 h5) ≤ 1/H`. A slice through `(a0,b0)` fixes the prime-to-ℓ parts and varies the ℓ-primary parts. Its relative trace is `N/ℓ^(e+f)`, where `e = v_ℓ(h3)` and `f = v_ℓ(h5)`.
- A cover check lifts the chosen fibres to the common torus with side lengths given by the respective least common multiples of the periods.

## Commands and functions

Run from the repo root. Commands print JSON. Classes use `00`, `01`, `10` and `11`. Targets and slice anchors accept signed integers.

| Command following `python3 -I analysis/wave4/tools/fk.py` | Output | Frozen functions |
| --- | --- | --- |
| `periods P` | `h3`, `h5`, sorted `supp`, `top_prime`, `top_prime_power` | `periods`, `support`, `top_prime`, `top_prime_power` |
| `weights P` | Four reduced rational strings | `periods`, `fibre_counts` with direct counting |
| `fibre P C Z` | Canonical pairs in increasing row order | `fibre` |
| `slice P C Z ELL A0 B0` | `[N,e,f]` for prime `ELL` | `slice_count` |
| `cover C FILE.json` | Integer count of uncovered cells | `uncovered` |

For cover, use an object such as `{"7":3,"11":2}` with one integer target per distinct inert prime. The reference checker refuses tori above 5,000,000 cells. For weights, direct counting costs `O(h3 h5 + p)` time per class and `O(p+h3+h5)` memory. Fibre enumeration uses `O(h3+h5)` time and up to `O(h5)` auxiliary memory, excluding output. A slice uses the fibre plus `ℓ^(e+f)` membership tests. A cover can take up to one membership test per prime per cell, plus the cost of building its fibres.

`python3 -I analysis/wave4/tools/fk_batch.py X --output-dir DIR` writes the two TSVs described in the [X00 task card](../codex/X00/README.md). The smallest-prime-factor sieve uses an unsigned integer array, `O(X)` storage and `O(X log log X)` sieve work. For each inert prime, the batch strips prime factors from `(p−1)/2` using modular exponentiation, factors the resulting orders with the same sieve and accumulates exact rational round masses. The supported batch bound is `0 ≤ X ≤ 10^7`.

## Tests and their sources

| Frozen test | Recorded fact or control |
| --- | --- |
| Beta-line periods, coverage and row fibres | ACP packet §3.5 and `independent_checks.BETA_LINE` |
| Erdős covering and order-2 checks | The recorded moduli `2,3,4,8,12,24` and primes `3,7,5,17,13,241` |
| Two same-coset cases | Wave 3 L1 adverse controls |
| L4 maxima | ACP table for orders 3, 5 and 7 below 3000 |
| Proposition H horizon | First inert-prime reciprocal crossing at 473899, checked with directed bounds |
| Zero target at 7 and five-point fibre at 19 | Wave 3 REF-N1a controls |
| Weight at 7 | Frozen class-00 value `2/9` |
| Round-3 list | Frozen round-mass census below `10^5` |
| Slice at 31 | Period valuations and the trivial trace bound |
| Two-prime torus | Frozen class-00 noncoverage control |

The Part 1 tests check the batch against the frozen period API through `10^5`, exercise every CLI command, and independently count uncovered cells by evaluating the congruences on the 15-by-15 control torus. The full replay checks every field of the frozen crude census.
