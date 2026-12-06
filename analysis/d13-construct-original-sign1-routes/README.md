# Original D13 (1,1) factor-to-route bridge

`original_route_from_prime_factors` constructs a native route from
prime factorizations of the quotient on the pinned original `j=10`
sign-1 progression. The scale is `F=q*p3` and the physical value is
`e=F*u`. Lean verifies the signed physical residue `290568067681`
modulo `32*3^21` and `e % 96 = 1` for every index.

## One or two prime factors and an exact route

The input is the original closed physical cut, `u ∣ R1`, the lower
bound `B=296728550909` for each prime divisor of `u`, and the original
blockwise residue premise. That last input states that a prime divisor
of a reduced stock block ordered by `M` has `p % M = 1 % M`.

Lean verifies `F < EL` and `EU < F*B^3` from the actual pinned cut.
Thus `1 < u < B^3`. Taking three prime factors, counting repeated
primes separately, would force `B^3 ≤ u`. Hence `u` is a prime or a
product of two primes. The product of the six pinned reduced stock
moduli is exactly `R1`. A prime divisor of `u` therefore divides a
listed block, and its unique label identifies a listed order.

For one factor the proof selects the exact singleton rule. For two
factors it selects the exact pair in the original list order,
including repeated labels. The product is congruent to one modulo
the gcd of the assigned orders. The proof also checks the original
order floor for each factor and the product floor for the pair.
It gives a prime witness for every block label appearing on the
chosen route and proves the exact `routeAt` Boolean.

## Prior premise replaced

`AttachRoute.lean` supplies the previous
`D13SourceBridge.NativeRouteAllocation eligible` from those inputs.
The optional pinned-cache replay type-checks this attachment against
the previously verified `Bridge.olean`. The earlier exclusion theorem
can consume the result directly. The source still must supply
the cut and reduced-stock support for an eligible candidate, the
per-prime lower bound, and the blockwise residues. Candidate
eligibility, terminal capture and authentic receipt products
remain external. Elliptic-group and Hasse premises are outside
this routing increment.

The previous 323-lane incidence computation is untouched. A
matching route is found by symbolic factor and list arguments.
The replay evaluates no archived lane or terminal table.
A strict-cut mutation at `u=5^3` proves why replacing `u<B^3`
with `u≤B^3` fails. Small controls check a genuine gcd-versus-lcm
difference and preserve a repeated block label.

## Source pins and replay

- The original rank order/stock data and library modules are copied
  from `D13-native-sign1-full-conditional-exclusion.zip` with
  SHA-256 `62b46ca1e283d03f3e92f2fe1f2d6b4e56089c723c10dd78816c7221867689fd`.
- The literal `R1` is copied in `StockData.lean` from
  `D13-original-sign1-stock-split.zip` with SHA-256
  `2a180a5d7f91c7adfda6e75a5f76c9b4f38aeaf386200cd9d1a7c58d2bc329d1`.
- The physical scale and both endpoints match the previous
  `D13-original-signed-full-exclusion.zip`, SHA-256
  `3911ca1499d6f07770bd1d781426b5ec47c0ae5322ab4e1bd6be47a01c5f82fb`.
  The optional attachment checks those equalities in Lean.
- The inherited verifier `verify_qp3_j12_full.py` has SHA-256
  `47707411375aa5ff717852354758957cabe6366a5413e6138dc6919bc2d64cd6`.
  Its literal `F*B^3>EU` and 27-rule list are used here on the
  original phase-10 rank row. The raw rank SHA-256 is
  `0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52`.

Run `bash replay.sh` from the source ZIP with Lean 4.28.0 Std release
commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b` and Python 3.
The optional attachment used the already checked cache on the
selected host

```bash
bash replay.sh --prior-cache DIRECTORY
```

The cache is separate from the plain-source bundle. Both modes
compile the new modules cold and audit their declaration dependencies.
