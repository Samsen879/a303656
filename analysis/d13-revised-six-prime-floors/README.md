# D13 revised prime floor for all six original reduced blocks

This bundle extends `D13-original-sign1-prime-floor.zip` (SHA-256
`72ce566177499cb270be957b91eb1f884aec2b29355c963ec6934f312e4dbeac`).
It covers the original j=10 low-s `(1,1)` sign-1 quotient. It reuses
the original ordered block identifiers, moduli, multiplicative orders, physical
cut, scale, route rows and unit proof for block 35. SHA256SUMS pins the
bundled sources. SOURCE-PINS.json pins the original archive and nested inputs.

## Scope

For each of the six reduced blocks, every prime divisor at least 4,230,241,393
is at least 5,190,672,568. The checked interval is inclusive
[4230241393, 5190672567]. The six-block primewise order proof restricts the
possible divisors to the indicated arithmetic progressions.

| Block | Order | First term | Terms | Last term | First uncovered term |
| --- | ---: | ---: | ---: | ---: | ---: |
| 29 | 2448 | 4230241921 | 392333 | 5190670657 | 5190673105 |
| 30 | 2736 | 4230241777 | 351035 | 5190670801 | 5190673537 |
| 31 | 5168 | 4230245729 | 185842 | 5190672017 | 5190677185 |
| 32 | 7344 | 4230246817 | 130777 | 5190665761 | 5190673105 |
| 33 | 8208 | 4230247249 | 117011 | 5190665329 | 5190673537 |
| 35 | 46512 | 4230266401 | 20649 | 5190646177 | 5190692689 |

For blocks 29–33, `certify_five.py` computes short chunk inverses with
exact Python arithmetic. Lean recomputes each balanced product and checks
the inverse with `decide +kernel`. The indexed `PowerCover` proof joins
every half-open index interval at its exact integer endpoint. Block 35
reuses its literal unit-control data and original checker. No factoring,
primality search, or replay up to the historical 296,728,550,909 floor is
needed for the bundle.

`six_revised_prime_floor` combines the local results for a quotient
dividing the exact reduced stock R1 under the inherited floor.
`original_route_with_inherited_floor` produces an original row under
these hypotheses and the original closed physical bounds. The kernel
checks the unchanged 27-row menu including its numerical floors, and checks
that the physical lower cut enforces every row floor. The original upper
bound still lies strictly below scale times 5190672568 cubed. The numerical
296,728,550,909 used to generate the published row floors remains in the
original menu metadata.

The earlier floor 4,230,241,393, original candidate eligibility and
source-to-stock divisibility remain premises. Terminal capture, receipts,
and exclusion of native candidates are outside this check.

## Controls

Lean rejects a block-29 interval header with its last index omitted. The
actual archived factor 3,650,447,809 divides the unreduced block 35. The
same one-term certificate passes on the reduced block and fails on the
unreduced block.

## Cold replay

Use official Lean 4.28.0 Std (release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`), Python at least 3.8, Bash and
coreutils. Replay builds in an empty temporary directory and audits 15
declarations against the usual Lean axioms.

```bash
unzip D13-original-sign1-six-prime-floors.zip
cd D13-original-sign1-six-prime-floors
bash replay.sh
```

To verify all six reduced moduli against the original archive during replay,
pass the exact `D13_fixed_U_mixed_q_order_caps.zip` (SHA-256
`0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`)
as the argument to `bash replay.sh`. This checks the nested source pins,
reads the archived removal data without running the archived verifiers, and
also regenerates the block-35 metadata byte for byte. Set `LEAN_BIN` to a
Lean executable path when needed. `LEAN_BUILD_JOBS` adjusts parallelism
(default 3, use 1 for a smaller memory budget).
