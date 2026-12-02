# N3 signed modular-ratio certificates

The checker uses Python 3.10 or newer and the standard library. The inputs are
the literal N3 bridge
`U²+V²=nk, W²−U²=rk`, with integer coordinates, positive `k`, and
`gcd(U,V,W)=1`. The suite is for the exact literal coefficients computed by
the checker. Its source checkout was pinned at
`21ca85cc4eb2058ea165ceedabeb60425532a54d`. The three sample PR heads are
separate from that checkout and were read at the commits below.

```sh
python -O verify.py samples.json --suite
python test_cli.py
```

The first command requires all 12 named runs and the maximal-modulus witness.
It prints the preflight result separately from the coverage counts. The
second invokes that same CLI on mutations and runs independent small integer
oracles. To replay one cover after preflight, use
`python verify.py samples.json --case 2161-small`. `make_samples.py`
regenerates the JSON from the published parameter schedules.

## The mathematical implication

**Primitive allocation.** The checker verifies the squarefree prime
factorization of `r`. Every allowed multiplier base is a distinct prime
dividing `r`, odd and 1 modulo 4. Take `W>0` and put `X=W-U, Y=W+U`.
Both are positive and odd, with `XY=rk`. If an odd prime divided both then
it would divide `W,U`. If it divided `k`, the sum-of-squares equation would
force it to divide `V), contradicting primitivity. Otherwise its exponent
in `rk` would be 1, contradicting the common divisor. Thus `gcd(X,Y)=1)
and each whole prime power in `rk` goes to exactly one side.

**Necessary seed.** The literal coefficients satisfy `v2(n)=6`,
`7|n`, `r≡1 mod 8` and `r≡3 mod 7`. Since `k` is odd, the
sum-of-squares valuation forces `8|U,V`: the smaller valuation of
`U,V` is 3, because equality of the two valuations would give an odd
valuation for their sum of squares. Then odd `W` implies `k≡1 mod 8`.
At 7, anisotropy gives `7|U,V`, and the unit `rk` is a square modulo 7.
Thus `k mod 7` is in `{3,5,6}`. Together these divisibilities give
`X≡Y mod 112`.

**Opposite pairs.** In the `opposite-pair` mode take `X=d*p^a` and
`Y=e*q^b`, with `d*e=r`, `p|d`, `q|e`. No division is needed.
The checker tests the seed and
`4*n*p^a*q^b-(d*p^a-e*q^b)^2 ∈ {4*v^2 mod m}` at each supplied modulus.
The declared `swap-u` uses the exact involution `U -> -U`, which
interchanges the sides and covers the reverse opposite allocation. Pair
cases make no claim about either same-side allocation.

**Signed ratios.** For bases `p,q,s` set `P0=p*q*s`.
Write `X=d0*A, Y=e0*B` with `d0*e0=r/P0`, and
`A*B=P0*k`. Anchor `d=p*d0, e=q*s*e0` and let
`h=q*s/B` in the residue ring. The checker verifies the bases are units
at **every** tested modulus, including the seed, so `B` and `h` are
units regardless of the original assignment. For
`t=(q*s/p)*(A/B)` we have
[
t=k h^2,\qquad dt-e=h(X-Y),\qquad
4nt-(dt-e)^2=4(hV)^2.
]
The square unit preserves the seed's mod-8 residue and mod-7 character.
For the anchor signs `(+,-,-)`, the coordinates in
`t=p^a*q^(-b)*s^(-c)` are the original positive exponents on sides that
agree with the anchor, and `-a-2` for an original exponent `a` on the
opposite side. Enumerating the entire signed residue grid therefore
covers all original assignments. With `swap-u`, the same bridge
involution selects `d0<=e0` in the complementary allocations. With
`none`, all `d0` are used. No coordinate swap is assumed.

**Exhaustion.** The checker validates every period by direct modular
powers. Period divisibility lets each old exponent residue `a` lift
exactly to `a+j*old` with `0<=j<new/old` on each axis. The checker
enumerates the seed and reconstructs the lift product from the validated
offsets. It recomputes `{4*v*v % m : 0<=v<m}` exactly. For triples it
pulls this predicate back along the inverse last-coordinate shifts and
intersects the resulting columns. The independent oracle performs a
literal Cartesian lift through period 120 without those tables.
Counts are checked after each lift, and the final domain must be empty.
Period residues include 0, which can represent a positive multiple of the
period. The separate persistence witness verifies a seed and square at
`gcd(p^5040-1,q^5040-1)`. It supplies no global bridge point.

## Certificate format

`samples.json` uses the exact-field schema enforced by `verify.py`.
All integers are JSON integers, parsed as unbounded Python integers.
Repeated JSON keys and unknown fields are rejected. The literal N3
premises and the baseline label are fixed by the checker.

- `factors` lists the complete factorization of `r`. Each
  `pocklington` record gives `n,a,factors` for a certified divisor of
  `n-1`. Leaves at most 100,000,000 use deterministic trial division.
  Larger leaves require their own certificate.
- A case gives its `id,source,bases,mode,symmetry`, its complete
  `allocations` (the actual `d` for pairs and the residual `d0` for
  signed cases), and `seed_period,seed_count,stages`. The checker derives
  the allocation domain before comparing the supplied list.
- A stage gives `period,moduli,count,lifts`. The shared `lifts` list
  must be exactly `0..period/old-1`; it is applied independently to each
  coordinate. Periods need only be valid, not minimal. Moduli need not
  be prime powers.
- An `obstructions` record gives `id,source,bases,period,allocation,
  exponents,modulus,root` for an oriented pair, where the root certifies
  the exact square-residue condition at the maximal modulus.
- `--suite` pins the case IDs, modes, supports, symmetry declarations,
  closing periods, witness ID and source-commit labels. The bundle
  contains the explicit test schedules. The verifier never queries a
  repository or runs a search for test moduli.

## Sources and boundary

- [#2158](https://github.com/Samsen879/a303656/pull/2158) at
  `076f8b201992910ffa1c3770bac71027b09fbcbe`
- [#2161](https://github.com/Samsen879/a303656/pull/2161) at
  `83a810294322e36348f5d3bcad016bd88f8e7895`
- [#2162](https://github.com/Samsen879/a303656/pull/2162) at
  `14e4bfb524dd3d4adcbcfc128ab9618fdee1a059`
- [#2146](https://github.com/Samsen879/a303656/pull/2146) for the literal
  bridge and its local seeds

The checker validates the stated modular exclusions for the literal bridge
and the case scopes above. The algebraic implication is proved in this
note. No usable Lean toolchain was found, so neither that implication nor
the Python engine is Lean-certified. The bundle contains no all-four
calculation and makes no decision about literal C or Sun's conjecture.


Parent replay: the exact seven-file transfer matched SHA-256 `494d263cbe728e948036652c4d5e3e2ff22c2ee34e5517aba213148e4995a7d4`; clean execution of both commands matched both supplied receipts byte for byte. The proof tool rejects malformed claims, has a separately coded early-grid oracle, and does not rely on running GitHub code.

[Download the original seven-file transfer archive](A303656-N3-signed-ratio-verifier.zip), 16506 bytes, SHA-256 `494d263cbe728e948036652c4d5e3e2ff22c2ee34e5517aba213148e4995a7d4`. It predates only this publication note.
