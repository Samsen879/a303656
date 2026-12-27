# X05 · Round masses and head catalogues

**Target:** HEAD-DATA (input for D-ARITH and D-HEAD). **Starts:** R1.

## Part 1 · round masses to `X = 10⁹`

1. Extend `_seed/data/round_mass/` with the X00 part-2 kernel. For every inert
   `p ≤ 10⁹`, record `h3, h5, top(p), top_pp(p), H_p`.
2. Weights: exact `w_p^c` for `p ≤ 2·10⁵` (FFT or direct count); crude `1/H_p`
   above, flagged as such.
3. Under both orders (top prime, top prime power), report:
   - round masses `M_c(k)`;
   - `Σ_k M_c(k)`, `Σ_k M_c(k)²`, and the tails `Σ_{k>K} M_c(k)²` for
     `K ∈ {13, 31, 100, 1000}`;
   - the profile `k·M_c(k)`.
4. The two-dimensional count `#{p ≤ X : top(p) = ℓ, H_p ∈ [2^j, 2^{j+1})}`, as
   data for D-ARITH (the joint smallness of the two orders).
5. Stability: compare `X = 10⁷, 10⁸, 10⁹`.

## Part 2 · head catalogues

1. **`N = 45045 = 3²·5·7·11·13`.**
   - Compute `g = gcd(9^N − 1, 25^N − 1)` (about 140k-bit operands).
   - Factor completely: trial division, then gmp-ecm, then SIQS/NFS for any
     cofactor up to 100 digits; record any unfactored cofactor.
   - List every inert `p` with `h3, h5 ∣ N`, with exact weights.
   - Independently verify each prime's orders.
2. **Catalogue extension (only if lane A asks, through an A6 card).**
   Extend the complete `H_p < B` catalogue from `B = 32768` to `B = 65536`,
   using the ACP construction (gcd of the products of `3^{2h} − 1` and
   `5^{2h} − 1` over odd `h < B`), with independent completeness checks as in
   ACP §3.1.
3. **Primes with both orders below `Y`.** From the catalogues, list all inert
   `p` with `max(h3, h5) < Y` for `Y ∈ {512, 2048, 16384, 32768}`, together with
   their `supp`. This shows directly which "small-order" primes populate the
   head rounds.

## Outputs

- `masses_<X>.json`, `profile.csv`, `joint_counts.csv`, `stability.md`;
- `head_45045.json` (factorization status, primes, weights);
- `small_order_lists/`;
- `SUMMARY.md`.
