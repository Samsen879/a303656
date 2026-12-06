# The fixed #3634 double-clock return and added-27 control

Lean 4.28.0 Std. The binary evaluator, generalized CRT solver, original menu labels and odd-depth norm obstruction are reused from the pinned source archives.

## Full-period transfer

`PellPeriodLocks` proves that a full two-column matrix return projects to each divisor modulus and returns the ordered state (1,1). Equal index classes modulo the period have equal literal residuals modulo the checked modulus. One positive witness point and a full return at the lcm of the lock moduli therefore prove the same positive, exact-depth residual exclusions along the whole index progression. The CRT adapter accepts the solver's joined class as a certificate of all starting residues.

## Fixed native progression

For M=3804710912=2^11·29²·47², the checked normalized index CRT gives J=19957768089026388943065600 and L=21948515196167894366799360. Lean checks both matrix columns at J modulo M and at L modulo the lcm of M and all three prime squares. The result is a full matrix return at every J+Lr, r≥0, with the following fixed exact depth-one locks.

| Label (c,d) | Shift | Prime | Residual modulo p² |
| --- | ---: | ---: | ---: |
| (0,0) | 2 | 211 | 92·211 |
| (0,1) | 6 | 97843 | 47538·97843 |
| (2,0) | 10 | 1187 | 236·1187 |

All three signed residuals are positive and have no representation by two integer squares. The starting height is checked modulo the exact joined prime-square class, and the local index 327612 independently verifies the 1187 digit. The published K=10467840 also checks as a full return.

## Added factor 27

For M27=102727194624, the checked normalized index CRT gives J27=463401537074153372160 and L27=560325628556020892160. It retains the full matrix return and both exact locks for 211 and 97843 on the enlarged-modulus progression. The published K27=31403520 checks as a full return. The shift-10 residue at J27 is 214 modulo 1187.

Every full return of M27 has index divisible by 9, by projecting to 27 and checking its nine residue addresses. Reduction by the verified 297 return modulo 1187 leaves precisely 33 candidate addresses divisible by 9. Certified binary reads reject all 33 for shift 10. The source addresses 21 and 275 do give shift-10 zeros modulo 1187, and neither is in this 9-class. Thus 1187 divides no shift-10 residual at any full return of this fixed enlarged modulus. This is a prime-specific obstruction.

The fixed-progressions proof makes no assertion about arbitrary double-clock exponents or coverage of the full original representation menu.

## Cold replay

Run `bash replay.sh` with official Lean 4.28.0 and the seven pinned input archives in the parent directory. Optionally pass their paths in uniform, nested, classification, menu, sparse, norm, freshness order. Set LEAN_BIN if using a direct Lean binary. The script checks source and archive hashes, rebuilds from scratch, and compares a declaration-level log. The only audited axioms are `propext`, `Classical.choice`, and `Quot.sound`.


Public source directories are also accepted, in this order:
1. [Uniform locks](https://github.com/Samsen879/a303656/tree/9143d0490c532cd59ec3b117e3fb4dc595344b7f/analysis/lean-uniform-odd-depth-generalized-crt)
2. [Nested split and binary Pell evaluator](https://github.com/Samsen879/a303656/tree/0068f858c69aa084b13c7b4e2dc87563ed259612/analysis/lean-common-split-lock-progression)
3. [Split-label classification](https://github.com/Samsen879/a303656/tree/f11183a12389ff8662b000f7310f55f533f279a4/analysis/lean-complete-split-label-classification)
4. [Original menu](https://github.com/Samsen879/a303656/tree/e982c73fd2b6795592c032ac56d265cb161f2b14/analysis/lean-exact-original-finite-menu)
5. [Sparse rejection](https://github.com/Samsen879/a303656/tree/9081fefb8c5184e35d81a613f2eb11518f6532e1/analysis/lean-sparse-inert-rejection-certificates)
6. [Norm obstruction](https://github.com/Samsen879/a303656/tree/c8d3c85d4701985c003dc958411d345ad4f88966/analysis/lean-odd-inert-norm-exclusion)
7. [Reflected freshness](https://github.com/Samsen879/a303656/tree/fe85cc7da047d5754922c836209a894b5d95aa86/analysis/lean-inert-prime-reflection-freshness)
