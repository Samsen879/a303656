# Native 223/727 paired counts on two fixed rows

This Lean 4.28.0 Std replay checks the native collision from [draft #2671](https://github.com/Samsen879/a303656/pull/2671), head `316f0e4eb5443ab9b32cf3f19d9f6ee527dd1540` over frozen main `21ca85cc4eb2058ea165ceedabeb60425532a54d`. It uses `j=1584*u` and `n=31+1584*v), fixing `u=7` for the compatible row and `u=1` for the incompatible row.

## Native arithmetic

`NativePair.lean` starts from the native integers `a+5b*sqrt(10)=gamma^j*beta^n`. The polynomial on the raw pair is exactly `25*V` for the actual target `V`; 25 is a unit at both primes. Kernel-certified binary modular powering checks the base tables and stride seeds. The order proof in `NativePairPeriods.lean` proves that two actual translated native states agree modulo both primes exactly when their stride-index difference is a multiple of 182. Agreement modulo both prime squares holds exactly at multiples of `182*223*727 = 29506022`. These are exact common state periods. The valuation masks are periodic on those stated blocks.

The base quotient periods used for the 223 and 727 tables are 14 and 91. The executable tables in `NativePairGates.lean` are proved equal to the exact native valuation-one tests. On each active local base class `v=a+q*k`, the finite Taylor congruence proves exactly one forbidden lift digit modulo its prime.

| Fixed u | Prime | Base residues a | Forbidden digits in local k |
|---:|---:|---|---|
| 7 | 223 | 0, 7 mod 14 | 158, 46 |
| 7 | 727 | 49 mod 91 | 443 |
| 1 | 223 | 3, 10 mod 14 | 205, 93 |
| 1 | 727 | 46 mod 91 | 152 |

On `u=7`, the joint base classes are exactly `v=49,140 mod 182`. At `v=49+182*k` the two forbidden digits of the joint coordinate are 192 mod 223 and 585 mod 727. At `v=140+182*k` they are 80 mod 223 and 221 mod 727. On `u=1`, the two base tables have no intersection. The native address `(j,n)=(11088,77647)` has exact valuation one at both primes. Lean also proves that each marginal occurs at a genuine address on the incompatible row.

## Exact finite counts

In a complete block of `29506022` indices the two marginal counts on either row are `4196244` and `323796`. Each compatible base class has `222*726=161172` indices where both valuations are exactly one. The joint counts are `322344` on `u=7` and zero on `u=1`. The joint counts also hold in shifted complete windows.

The compatible joint fraction is exactly seven times the product of the two finite marginal fractions. On the incompatible row the joint fraction is zero and both marginals are positive. This is a finite counterexample in both directions. The theorem concerns exact valuation one at these two primes on the two fixed rows. Natural density and other gates are outside its scope.

## Replay

Run `LEAN=/path/to/lean ./replay.sh` with Lean 4.28.0 Std, commit `7e01a1bf5c70fc6167d49c345d3bf80596e9a79b`. Leave `LEAN` unset if that executable is on PATH. The script checks hashes, builds all sources in an empty temporary directory, audits theorem dependencies and runs an independent executable enumeration of the local periods and the compatible joint classes.
