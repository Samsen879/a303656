# Complete inherited-floor lanes for original D13 sign 1

This increment uses the original six-block stock and the inherited floor
4,230,241,393. The origin of the archived batch commitments is the pinned
`D13_fixed_U_weighted_complement.zip` verifier inside the order-caps archive.
The prior inherited audit regenerated those commitments and checked the
exact transfer of each archived modulus to its current reduced block.

The new Lean lanes cover all residue-class terms in [2,4230241392] for the
three formerly open blocks.

| Block | Order | First | Terms | Last | First uncovered |
| --- | ---: | ---: | ---: | ---: | ---: |
| 29 | 2448 | 2449 | 1728039 | 4230239473 | 4230241921 |
| 30 | 2736 | 2737 | 1546140 | 4230239041 | 4230241777 |
| 31 | 5168 | 5169 | 818545 | 4230240561 | 4230245729 |

The exporter reads only the requested pinned rows and regenerates exact
chunk inverses on the current reduced moduli. The existing `PowerCover`
proof checks products with `decide +kernel` using chunks of at most
1,024 terms and up to eight checks per source file. Its indexed endpoints
join exactly. The primewise order proof places each prime divisor of the
selected reduced modulus at an index in that exact range. The omitted-tail
controls reject each of the three native windows shortened by one term.

`inherited_formerly_open_candidate_blocks` supplies the open inputs of the
prior three-lane theorem. The optional `all` replay also checks the three
prior inherited lanes and verifies `original_candidate_inherited_floor`
in `JoinInherited.lean`. For an original quotient u this provides the
inherited-floor premise from u dividing the exact reduced stock R1.
The existing revised-floor route theorem takes this premise. The replay
leaves the previously checked upper intervals, candidate eligibility,
physical bounds, terminal capture and receipts outside its scope.

## Portable replay

Use Lean 4.28.0 Std (release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`), Python 3.8 or newer, Bash and
coreutils. The exact external archive is
`D13_fixed_U_mixed_q_order_caps.zip`, SHA-256
`0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`.

Use the [assembled #2908 sources](https://github.com/Samsen879/a303656/tree/2e27e525d8c612538aa860e8d8c5173863ef6d22/analysis/d13-revised-six-prime-floors)
and the [exact #2915 audit source](https://github.com/Samsen879/a303656/tree/977119e08b9687598d42453ee2a04b32d1864e37/analysis/d13-audit-original-inherited-prime-floor)
as the second and third arguments. Both are checked per file, no ZIP required.

```bash
bash replay.sh "$ORDER_CAPS" "$SIX_REVISED_FLOORS" "$INHERITED_AUDIT" remaining
bash replay.sh "$ORDER_CAPS" "$SIX_REVISED_FLOORS" "$INHERITED_AUDIT" all
```

Set the three variables to absolute paths. The default `remaining` replay
checks just blocks 29, 30 and 31. For faster single-lane review use
`31` as the fourth argument. Each mode builds in an empty directory and
audits its declarations. Set `LEAN_BIN` if needed and `LEAN_BUILD_JOBS`
to adjust parallelism (default 3). The replay performs only the pinned
progression arithmetic and proof compilation.
