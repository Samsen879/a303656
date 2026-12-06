# D13 original complementary allocation by one gcd

Write Q = f[28]*P, using `topBlock*knownP` from the original pinned
stock data. Lean checks the literal factorization
`S = Q*(H*C*stockR)` and `Q.Coprime (H*C*stockR)`.
For an original axis product `d*t = S` it proves

```text
gcd(d,Q) * gcd(t,Q) = Q.
```

If `t=C*k` (or `C divides t` and `k=t/C`), the checked
`C.Coprime Q` permits normalization. Put D = gcd(d,Q). Then

```text
gcd(k,Q) = Q/D.
Q divides k iff D=1.
For every A dividing Q, A divides k iff A divides Q/D iff D divides Q/A.
```

The generic proof preserves prime multiplicities, even when the two
allocated parts share a prime. It uses divisibility into both Q*Q and
the full product, plus the exact coprimality of the remaining stock.

We also check `H.Coprime Q` and `F.Coprime Q`. Thus D equals
`gcd(d/H,Q)` whenever H divides d, and equals `gcd(u,Q)` at
the recovered split `d=H*(F*u)`. The optional attachment applies the
already checked source-sector and stock-equivalence proofs to obtain
`rowU i divides stockR1 iff d.Coprime Q` at the recovered native row.
It also computes the exact complementary share Q/D in that theorem.

## Controls and remaining scope

- At index 8 of the original sign-1 row, the physical exponent e
  passes both closed endpoints and its full signed residue. The raw
  value H*e has gcd 17 with Q, and e fails divisibility into original N.
  This is a control for phase and cut alone.
- The literal archived mixed divisor has sign 17 and gives an exact
  complement, axis product, and H-free sector inside the physical cut.
  The missing share of Q is exactly its recorded `controlU`.
  The source archive records this divisor as an exact-square negative.
- A synthetic case splits Q=12 into shares 6 and 2, preserving the
  shared factor 2. Another exercises failure with a noncoprime
  remaining stock.

The two native controls cover different hypotheses. Whether actual
eligible sign-1 candidates force the resulting gcd to be one remains
external. The attachment keeps the exact sector, mandatory scale,
phase and physical bounds explicit. Candidate eligibility, terminal
capture and native receipt products are outside this proof.

## Pinned replay

Use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, Python 3.8 or newer, Bash
and coreutils. Apply the plain patch in an empty directory, or extract
the source ZIP. The two original inputs are

- `D13_fixed_U_mixed_q_order_caps.zip` SHA-256
  `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`
- `D13-original-sign1-stock-split.zip` SHA-256
  `2a180a5d7f91c7adfda6e75a5f76c9b4f38aeaf386200cd9d1a7c58d2bc329d1`

The extractor binds the saved mixed divisor to its literal in the
pinned archived verifier. It stages two constant-only Lean modules.
The standard replay compiles the new main proof from an empty build
directory and audits 17 declarations.

```bash
bash replay.sh "$ORDER_CAPS" "$STOCK_SPLIT"
bash replay.sh "$ORDER_CAPS" "$STOCK_SPLIT" "$SECTOR_CACHE" "$ALLOCATION_CACHE" "$ROUTE_CACHE"
```

The optional attachment reuses locally compiled caches from [#2930](https://github.com/Samsen879/a303656/pull/2930), [#2926](https://github.com/Samsen879/a303656/pull/2926), and the inherited route build. The script checks SHA-256 for the two retained objects. The uncached main proof is independent of these objects; the separately checked attachment audits one more declaration. Neither mode replays row, floor, or certificate lanes.
