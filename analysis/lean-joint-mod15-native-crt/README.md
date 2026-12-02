# Joint mod-15 residue kernel

This standalone Lean 4.28.0 Std bundle formalizes the finite CRT step and
native controls from the [pinned #2784 proof](https://raw.githubusercontent.com/Samsen879/a303656/22fa31a1606c3303b36bd6314a504888d1668b92/analysis/ordinary-joint-mod15-squarefree-determinant-correlation/PROOF.md).

## Arithmetic

`MatrixCRT.lean` reduces each matrix entry modulo 3 and 5 and reconstructs
it by the scalar map `(r3,r5) ↦ 10*r3 + 6*r5 mod 15`. The two maps are
inverses. Reduction preserves addition, subtraction, multiplication,
the determinant, and both inverse chart maps to a pair of signed two-square
vectors. The odd chart uses the respective inverses of 2, which are 8
modulo 15, 2 modulo 3, and 3 modulo 5. The theorem `constraints_iff`
identifies a simultaneous determinant-and-two-norm constraint modulo 15
with the two local constraints. The represented residue $j$ gives norm
targets $j-s$ and $j-t$ for shifts $s,t$.

## Finite product count

`ProductCount.lean` proves that filtering a Cartesian product by one
predicate on each factor gives the product of the filtered lists. The
CRT-specialized theorems prove completeness and absence of duplicates
for the matrix enumeration. In `constrained_count`, the size of the
joint determinant-and-norm fiber is the product of the local sizes.
Arbitrary extra Boolean filters at either prime are allowed.

For every prescribed determinant, requiring the top row to be nonzero
at each prime yields $24\cdot120=2880$ matrices modulo 15.
These are finite class counts.

## Native controls

| Shifts and atom | Integer matrix in the indicated chart | Reduced restrictions and exact count |
| --- | --- | --- |
| $26,206$ at $n=206$ | Even chart `[[3,6],[-6,3]]`, determinant 45 | Zero at 3, rank one at 5. The joint fiber has $1\cdot80=80$ classes. |
| $2,152$ at $n=202$ | Odd chart `[[5,0],[0,15]]`, determinant 75 | Rank one at 3, zero at 5. The joint fiber has $16\cdot1=16$ classes. |
| $26,86$, physical residue $j=11\bmod 15$ | The even chart has determinant 15. The gap is 60. | With both nonzero filters, the common zero-norm class has $0\cdot80=0$ classes. |

The first two controls retain the original exponent labels, verify the
signed vector norms over the integers, and certify that the native
matrices belong to the stated joint fibers. The third checks emptiness
of the specified finite residue fiber under the two nonzero filters.

`Replay.lean` independently enumerates the 50,625 matrices directly from
their entries modulo 15 and rechecks the three joint counts and the
fixed-determinant count. This executable check is separate from the
kernel proofs.

## Replay

Use Lean 4.28.0 Release, commit
`7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. From the unpacked directory,
run `./replay.sh` using the included Elan pin or set `LEAN` explicitly.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The script verifies the source manifest, compiles in a clean temporary
directory, audits 37 declarations using the standard Lean axioms, and
runs the executable checks.
