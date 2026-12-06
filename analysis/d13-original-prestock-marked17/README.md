# D13 original sign-1 eligibility before stock membership

The target is the original j=10, sign-1 row on frozen main
`21ca85cc4eb2058ea165ceedabeb60425532a54d`. Write
`Q = f[28]*P`, `D = gcd(d,Q)`. The prior complement theorem
identifies `D = 1` with `Q divides t/C` at the exact source split.
This increment investigates which upstream predicates can be used
before that stock test.

## Source audit

The pinned phase-10 wrapper imports the pinned phase-12 verifier's
setup and changes the phase parameter to 10. The verifier's
`exact(s,u)` forms `e=F*s*u`. Its assertion on line 144 includes
`e divides N`, the closed e and k bounds, and `gcd(e,R)=F*u`.
It also asserts `f[25] divides k` and positivity of the signed height
and both radicands. Line 151 returns the two **exact integer square**
tests. In the call with s=1 the stock assertion is
`gcd(e,R)=e`. After that assertion the complement theorem applies.
For an explicit upstream source decomposition, the s label is the known
part of e. Attaching the label s=1 to a pre-stock address requires that
source allocation.

| Predicate | Scope before stock membership |
| --- | --- |
| Exact quotient, physical cut and positive signed trace | These are original arithmetic requirements. In the fixed complement sector the source writes `d=H*e`, `t=C*k`, `e*k=N`. An address in the e cut still needs the exact quotient. |
| Both integer squares | Genuine requirements on the representation. The raw equations used in Lean are `e*k=N`, `T+13*H*e=C*k`, `L²+T²=sigma` and `M²+T²=sigma+52*A`. Modular square reads are projections of those equalities. |
| Signed phase and ternary mark | With `j=v3(L)=v3(M)`, the archived proof gives the required radicand residue `3^(2j) mod 3^(2j+1)` and keeps the original mod-32 sign. The signed progression represents this local condition. It supplies neither integer square root nor stock allocation. |
| Modulo 19 | The pinned raw N is a unit at 19. The exact quotient makes e a unit there. The existing modulo-19 theorem proves the ordinary gate from the raw equations and pinned residues, before membership in stock. |
| Marked modulo 17 | The existing ordinary gate assumes a unit. The archived formula on line 98 uses `h=v17(E)` for `e=E*u` and explicitly requires `u%17` to be nonzero. Only then is that h the mark of e. The exact raw implication in this increment branches on the actual exponent e and requires no residual factorization. |
| Order and cap | The archived bounds use the decomposition `e=F*s*u` with `s divides P` and `u divides R1`. The cap `F*B³>EU` and the floor apply to genuine residual primes, counting repetitions. The individual order or pair gcd route is a necessary projected condition on that residual factor. Applying it directly to `e/F` uses the s=1 allocation. The signed-interval and cross-phase source distinguish projected addresses from actual divisors and exact square reads. |
| Large known block f[25] | The weighted predecessor derives this whole-block placement under the inherited residual lower bound and the known-part cap in its source sector. It gives one required placement on k. The source continues to carry the remaining known part separately. |

This is a static source audit. The replay checks the hashes and syntax of
the named verifier fragments. It executes no inherited verifiers.

## New Lean result

`all_marks_before_stock` says that the four raw equalities above imply
the exact marked local gate modulo 17. The pinned constants give
`N=289*N0`, `N0%17=1`, and `(sigma+52*A)/289%17=1`. The
mark is at most two. For h=1, Lean derives `17 divides k,T,M`,
proves the exact divided upper equation, and gets the ordinary left
read `L²=9 mod 17`. When h=0 or h=2, it uses both ordinary square
reads. The masks on the normalized unit `e/17^h mod 17` are exact
finite projections.

| h | Accepted normalized units modulo 17 |
| --- | --- |
| 0 | 2, 3, 4, 5, 12, 13, 14, 15 |
| 1 | 1, 2, 4, 6, 8, 9, 11, 13, 15, 16 |
| 2 | 1, 3, 5, 8, 9, 12, 14, 16 |

The theorem `ordinary_qp3_gate_of_raw_unit` recovers the original
ordinary row list when the raw unit is supplied. Both positive marks
have local survivors. Lean also checks that mark 1 rejects normalized
unit 3 and mark 2 rejects normalized unit 2. As 17 divides the actual
P, a genuine positive-mark exponent would have 17 dividing its
allocation gcd. This does not provide such a genuine exponent.

## Literal source control

The archive's saved mixed qp3 divisor lies in the physical e cut and
has its true complementary quotient and positive signed trace. Its
original sign is 17, and it survives both ordinary local square tests
at 17 and 19. Its two exact radicands have residues 11 and 21 modulo
23. Lean proves both values nonsquare, so this is a genuine
local-survival and exact-square exclusion in the archived control's
own sector. No full-eligibility counterexample on the original sign-1
row is supplied. Deriving D=1 from the pre-stock predicates for
every actual eligible candidate, and the terminal and receipt
obligations, remain outside this increment.

## Cold replay and digests

Use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`, Python 3.8 or newer,
Bash and coreutils. Apply the plain patch in an empty directory, or
extract the source ZIP.

```bash
bash replay.sh "$ORDER_CAPS" "$STOCK_SPLIT"
bash replay.sh "$ORDER_CAPS" "$STOCK_SPLIT" "$SOURCE_ROOT"
```

Use absolute paths. The two archives are
`D13_fixed_U_mixed_q_order_caps.zip` and
`D13-original-sign1-stock-split.zip`. `SOURCE-PINS.json` records their
exact digests, nested literal and source digests, and the optional
source-root-relative paths. The optional third argument checks the
original phase-10 inheritance and predicate scope against those exact
files. Root independently reran the optional source audit.
The replay stages only the two literal Lean modules in a temporary
directory and audits 16 declarations. The artifact contains plain
source, digests and this scope note. It includes no original archives
or receipt data and runs no native or prime-floor lanes.
