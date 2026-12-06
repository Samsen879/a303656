# D13 inherited prime-floor provenance and scoped replay

The original sign-1 route uses the exact inherited floor 4,230,241,393.
This increment audits that floor on the six actual reduced stock blocks.
It builds on the existing six revised-floor certificates from 4,230,241,393
through 5,190,672,567. Those revised windows are outside this replay.

## Origin

The originating source is the nested
`D13_fixed_U_weighted_complement.zip`, SHA-256
`c34f5af38cbeb7c3d6b16611b2e3dbfeddf24e85b7a7d6a3876aecf41d784d2f`.
Its `PROOF.md` lines 32–55 describe the interval certificate.
`verify_weighted_complement.py` lines 29–43 strip the older known factors,
and lines 51–85 give exact batches and their commitments. The upper physical
endpoint divided by 2^160 floors to 4,230,241,392. The progression scan is
over the closed interval [2,4230241392]. The later `verify_fast_phases.py`,
line 33 and lines 181–186, uses that cutoff as a preceding least-prime bound
for interpolation. That later phase proof is outside the replay.

The Python script reads literal tables from the pinned archives, derives
old moduli and current reductions, and runs only these six batch-product
checks. It computes actual integer products in 1,024-term batches, checks
each GCD is one, and verifies SHA-256 of the exact archived
`start:stop:gcd` transcript with a newline after each batch. It also recomputes a complete product
residue and checks its inverse on each current reduced block. Exact
divisibility from current to archived moduli is checked for all six.
The two nonidentity transfers are block 29 (remove q times p2) and block
32 (remove p3). No historical verification program is executed.

| Native block | Exact order | Terms | Archived batches | Replay scope |
| --- | ---: | ---: | ---: | --- |
| 29 | 2448 | 1728039 | 1688 | Python |
| 30 | 2736 | 1546140 | 1510 | Python |
| 31 | 5168 | 818545 | 800 | Python |
| 32 | 7344 | 576013 | 563 | Python and Lean kernel |
| 33 | 8208 | 515380 | 504 | Python and Lean kernel |
| 35 | 46512 | 90949 | 89 | Python and Lean kernel |

## Lean boundary

`inherited_of_power_cover` derives the inherited floor for a native
block from a correctly indexed complete unit cover and the proved
primewise order congruence. Its endpoint test covers the last possible
progression term below the floor. For blocks 32, 33 and 35 the selected
replay regenerates the exact chunk inverses and the Lean kernel recomputes
each chunk product from the current modulus and progression parameters.
The omitted-tail control rejects a shortened block-33 window. The
unreduced block-35 control detects the actual removed divisor 3650447809.

`inherited_for_original_candidate` is a replacement for the inherited-floor
argument of the existing `original_route_with_inherited_floor`. It takes
exact stock divisibility and the lower bound only for prime divisors common
to this candidate and a block labeled 29, 30 or 31. The other three native
block premises are discharged in Lean. The three broader rows have exact
Python evidence. Internalizing them would check another 4,092,724 terms
with the same generator. Eligibility, stock divisibility, terminal capture
and receipts remain external.

## Reproduction

The inputs are the original `D13_fixed_U_mixed_q_order_caps.zip`
(SHA-256 `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`)
and the existing `D13-original-sign1-six-prime-floors.zip`
(SHA-256 `23fa74d1fbd769266965e81273e39a674bb4ce269443011886af504e4cb57630`).

```bash
python3 audit_floor.py /path/to/order-caps.zip /path/to/assembled-six-floors
bash replay.sh /path/to/order-caps.zip /path/to/assembled-six-floors
```

The first command checks all six arithmetic rows using Python 3.8 or newer.
The second also builds only the needed imported Lean sources and the three
specified kernel lanes in an empty directory, then audits nine declarations.
Use Lean 4.28.0 Std release commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. Set `LEAN_BIN` if the executable
is outside PATH. `LEAN_BUILD_JOBS` controls parallelism (default 3).

`audit_floor.py --generate <directory> --blocks 29 30 31` after the two
archive arguments can generate inputs for the remaining kernel lanes.
Those lanes are outside the supplied Lean audit. No new factorization is
performed by either replay.


Use the exact [#2908 overlay](https://github.com/Samsen879/a303656/tree/2e27e525d8c612538aa860e8d8c5173863ef6d22/analysis/d13-revised-six-prime-floors),
assembled using its instructions, for the second argument.
PRIOR-SOURCE.sha256 checks every prior ordinary file used by the audit.
The pinned historical order-caps archive remains the first argument; it
is not copied into this draft.
