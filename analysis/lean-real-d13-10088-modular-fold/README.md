# D13 archived block-31 fold to clip 10088

This bundle transfers the original D13 phase j=10, window (1,1) archived
receipt fold from [PR #2841](https://github.com/Samsen879/a303656/pull/2841),
head [c8b6c985ea87c28908af6020c6e45ed57683cbc3](https://github.com/Samsen879/a303656/commit/c8b6c985ea87c28908af6020c6e45ed57683cbc3).
The published checksum manifest pins the rank, both new plans, and both
reference certificates. The published README also pins the six raw archives.
The archive README and the repository README have separate hashes.

## Certificate

| Plan owner | Original plan | Half-open clip IDs |
| --- | --- | --- |
| 0 | first | `[0,960)` |
| 1 | next | `[960,3840)` |
| 2 | third, resumed in fourth archive | `[3840,6720)` |
| 3 | fourth optional | `[6720,6888)` |
| 4 | fifth main | `[6888,8328)` |
| 5 | fifth extra | `[8328,8472)` |
| 6 | sixth main | `[8472,9912)` |
| 7 | sixth extra | `[9912,10088)` |

The Python exporter opens pinned ZIPs read-only and uses only standard-library
code. It checks rank, plan, stock and receipt identity, the receipt JSON seal,
and the clip index endpoints. It recovers per-clip residues from the archived
mask residues and checks the receipt products and gcds. It computes group
products and independently folds the same per-clip list directly. For the
omission, it drops record 8472 before refolding and recomputes group 6 over
`[8473,9912)`. Both passes compare the exact residues, gcds, coverage and sums
of reported counts to the two pinned published certificates. The fifth-wave
calibration copies are excluded.

Lean loads eight grouped residues per case. The kernel checks the modulus
has 3,635 bits, composition at the sixth-wave seam, both exact residues and
both gcds, and the real grouped prefix coverage. The intact list can issue
a unit report for the prefix. It cannot issue one for the full endpoint
16,001, for any proposed manifest or residue. The omission has a different
residue with gcd 1 and cannot issue a report for any window containing
clip ID 8472. Proofs use `decide +kernel` for the finite large arithmetic.

| Value | SHA-256 of canonical lowercase hexadecimal without prefix or newline |
| --- | --- |
| Block-31 modulus | `380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c` |
| Covered residue | `f2c539b96b10212fa0c248ff27c05034fc106905a8795f1b20cd48201140e593` |
| Omission residue | `f7a0495388f4368a3e1a6d16fff0d11c3d2ea1facbe93c4ae8bba4e3aba05527` |

The archive-to-group calculation and certificate matching run in Python.
Lean proves the grouped arithmetic and coverage claims for the resulting
data. Source authenticity and agreement of the archived residues with
native terminal streams remain external. The replay reads no terminal
streams and runs no production code.

## Cold replay

Use Python 3, a POSIX shell, `sha256sum` and Lean 4.28.0 Std release
commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. Point the command at
the six unchanged `D13_fixed_U_qp3_j10_s1_{first,next,third,fourth,fifth,sixth}_raw.zip`
files. The archives are separate from this source bundle.

```sh
LEAN=/path/to/lean-4.28.0/bin/lean sh replay.sh /path/to/raw-archives
```

The pinned Elan toolchain also works without setting `LEAN`. Use
`sh replay.sh --lean-only` to check the already exported fixture.
The replay checks source hashes, compiles from clean sources, audits
39 theorem declarations, and executes the CLI controls.
The four library sources come unchanged from
`D13-modular-receipt-fold.zip`, SHA-256
`9eb94b52a11b8c25ecaafc33fdbba2e2490c94373e9c94fe2687335ce36dc65f`.
