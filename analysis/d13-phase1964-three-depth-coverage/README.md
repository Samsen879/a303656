# Audited three-depth union for D13 phase 1964

This is a Python-only coverage receipt for the original j=1 signed
(443713,17), state-1, owner-31 singleton with T^2=1964 modulo 4297
and both radicands square units at 47. It covers the upper-53-nonunit
subset of that exact chart. There is no product replay or scan of
pending phase fibers.

## Valuation partition

Write p=53, C=sigma+52A, V=g(N/E), K=13HE and
R(u)=C*u^2-(V-K*u^2)^2. The original exact equations e=E*u and ek=N
give u*k=N/E and T=g*k-K*u, hence R(u)=u^2*(C-T^2). For an original
upper square, R(u) is an integer square. A genuine singleton divides
the pinned stock M31, which is coprime to 53, 47 and 4297, so u is a
unit at those primes.

Consider r=R(u) modulo p^6. If r is nonzero, its valuation v<6 and
unit residue modulo p are the valuation and unit residue of R(u)
at that depth. If R(u) is a square and p divides it, the only
nonzero-residue possibilities are v=2 or v=4 with a square leading
unit. If r=0, the p^6 divisibility test holds whether R(u) is
actually zero or has deeper positive valuation. This gives disjoint
branches:

| Profile | Receipt |
|---|---|
| v=2 with square leading unit | #3460 |
| v=4 with square leading unit | #3480 |
| R(u)=0 modulo 53^6 | #3434 |

The checker's general even-cap profile calculation enumerates just
261 profiles for p=53, cap 6. It generates the allowed square
profiles independently from the possible valuations of a square
root and its unit digit. Exactly 26, 26 and 1 profiles route to the
three branches. This is an exhaustive check of the compressed
profile predicate, justified by the valuation argument, not an
enumeration modulo 53^6.

## Exact source and coverage

The pinned receipts use the same immutable original inputs and
signed physical bounds. The coverage pass checks the exact four
simple 53-roots and their lifts through depth six. For the four
previously certified phase tags it verifies their four explicit
preimages each by the degree-four equation, with no scan over q.
The original denominator is e=E*u, and the common geometry requires
both inclusive bounds on u and e, the original step, and the
denominator phase e=17 mod 32.

- [#3460 at 4e2f20b0b88bbecf54458cc301bf259aa5001522](https://github.com/Samsen879/a303656/tree/4e2f20b0b88bbecf54458cc301bf259aa5001522/analysis/d13-grouped-t24-stock-coset)
  proved a unit product on the union of its four depth-two phase
  fibers. The checker reconstructs the shared complete-block cut
  from the 16 known residue classes and checks the two fringes for
  the phase-1964 subset by CRT and exact floor counts. The selected
  subset has 2,631,908,423 addresses. A subproduct of a unit stock
  product is a unit, so no separate numerical product is needed.
- [#3480 at 56fdbad7239c61de92b31b1024cff0ce9fbfd42e](https://github.com/Samsen879/a303656/tree/56fdbad7239c61de92b31b1024cff0ce9fbfd42e/analysis/d13-phase1964-depth-four)
  has 16 exact depth-four rows and 936,943 addresses. The checker
  regenerates each CRT row's first index, step, span, retained count
  and both retained endpoints. It checks gcds and the fold of the
  16 already computed row residues.
- [#3434 at afa974bf78666b959036d80aee039fa6e7c161f6](https://github.com/Samsen879/a303656/tree/afa974bf78666b959036d80aee039fa6e7c161f6/analysis/d13-state1-stock-depth53)
  proved unit products over all four clipped 53^6 progressions in
  the original singleton. The checker independently recovers all
  four progressions and their 1,072,811 addresses each. That broad
  source count is not the count of the phase-1964 subset. Every
  zero residue in our scope belongs to this source coverage.

All three stock-product results are inherited from the exact named
replays. The new receipt verifies the scope, routing, exact
geometry, and the stored depth-four residue fold. It does not treat
source hashes as proofs of product arithmetic. With the inherited
unit products, a literal u>1 dividing M31 would divide the product
in its routed branch, a contradiction.

## Controls

All controls use genuine original-chart residues. The depth-three and
depth-five examples pass the selected phase and both 47 gates, and
have leading digit 1. Their parity rejects them before any receipt
routing. An actual nonzero polynomial value reduces to zero modulo
53^6 and routes to #3434. The fixture regeneration rechecks the
literal nonzero value's hash and its nonzero N mod (E*u).

The last admitted matching address on the first depth-four row is
315187293678668052476561. The next matching address on that same
row, 315187350450949522536785, still has phase 1964, both 47 gates,
exact depth four and a square leading digit. Its e is above the
original upper cut, so the union returns no receipt. Local
congruences alone would accept it.

## Replay

Python 3.10 or later, tested with Python 3.12.16.
The prior proof sources are included as pinned provenance inputs.
The coverage checker reads them but never runs them. Lean 4.28.0
remains unavailable and no formal compilation occurred.

    sha256sum -c SHA256SUMS
    python3 -B check_union.py --expect expected.json

For full fixture regeneration, stage the first five immutable inputs
by basename from [#3460 INPUTS.txt](https://github.com/Samsen879/a303656/blob/4e2f20b0b88bbecf54458cc301bf259aa5001522/analysis/d13-grouped-t24-stock-coset/INPUTS.txt)
and pass --inputs INPUT_DIR. Their hashes are embedded in the checker.
No original nested archive is included.
