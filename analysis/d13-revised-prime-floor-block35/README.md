# D13 original sign-1 prime-floor bridge

This source-only increment concerns the original j=10 low-s `(1,1)` route,
with the original signed quotient and physical endpoints imported unchanged
from the checked native factor-routing and six-block-residue increment.
The upstream files are bundled byte-for-byte from
`D13-original-six-block-residues.zip` (SHA-256
`33e6adedeaebb774cb76b33e69c4d39bd2e8a545d7692177c5d1a78c7e7e819d`).

## What the archive supplies

The pinned `D13_fixed_U_mixed_q_order_caps.zip` includes an exact deterministic
replay, `verify_mixed_q_order_caps.py` and `fast_progression.cpp`. The verifier
recomputes products and checks gcd 1 and product SHA-256 on both ranges
[4230241393,20205053355] and [20205053356,296728550908] for all six blocks
29, 30, 31, 32, 33 and 35. Its twelve rows contain counts, chunk widths and
hashed commitments to finished products. The archive supplies neither the
finished residues nor modular inverses or a standalone per-chunk coverage
certificate for those ranges. The published floor is 296728550909. This
increment reads the archive for source pins and does not execute that replay.
The inherited floor 4230241393 comes from the nested `verify_fast_phases.py`
cutoff 4230241392 and is still an explicit premise.

## Kernel results

- `ProgressionFloor.lean` checks exact progression product inverses. Indexed
  certified chunks join at exact endpoints. A common divisor of both the
  modulus and a progression term in the covered range must be one.
- The original upper physical cut divided by its positive scale floors to
  139852715053901899673197607380, between 5190672567 cubed (inclusive) and
  5190672568 cubed (exclusive). The inherited floor alone fails the strict
  cube test. The revised uniform floor 5190672568 suffices, including repeated
  primes as separate factors.
- The 21,879-bit reduced block 35 is checked from the inherited floor up to
  5190672567 inclusive. Its 20,649 candidate terms start at 4230266401 with
  step 46512. The last is 5190646177 and the first uncovered term is 5190692689.
  The prior order certificate gives that residue for every prime divisor of
  the reduced block. Python generates modular inverses for 81 bounded chunks
  and Lean recomputes the products and checks the inverses with
  `decide +kernel`. No native-compiler trust is needed for the declarations.
- The archived factor 3650447809 divides the original unreduced block 35 and
  is in its order residue class. The same one-term inverse certificate is
  accepted for the reduced block and rejected for the unreduced block.
- `original_route_with_partial_floor` returns a row of the original menu,
  including the original numeric row floor, congruence and edge witnesses.
  The physical lower cut enforces every original row floor. In particular
  the revision requires no new rows, no physical cut changes and no new
  finite incidence run.

## Explicit premises

The revised floor for the other five reduced blocks in the interval from
the inherited floor is open in this bundle. The original signed input's
eligibility, stock divisibility by the exact reduced stock R1, and the
inherited floor are also explicit inputs to the application. The theorem
begins with an index of the fixed signed quotient and the exact physical
bounds. It does not verify terminal capture or receipts. It does not assume
or prove primality of any entire reduced block.

## Cold replay

Use the official Lean 4.28.0 release (commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`), Python 3.8 or newer,
Bash and coreutils. The replay builds in an empty temporary directory and
audits declarations against Lean's usual axioms.

```bash
unzip D13-original-sign1-prime-floor.zip
cd D13-original-sign1-prime-floor
bash replay.sh
bash replay.sh /path/to/D13_fixed_U_mixed_q_order_caps.zip
```

The second form also verifies the exact archival bytes and byte-for-byte
regeneration of `FloorData.lean`. Set `LEAN_BIN` to a direct path if needed.
