# Exact progression retiling in Lean 4.28.0 Std

## What the proof supplies

`product_split` splits a progression at any adjacent cut.
`product_double` gives $P_{2h}(X)=P_h(X)P_h(X+h)$ modulo the fixed stock
modulus, where $P_h(X)=\prod_{i<h}(a+d(X+i))$.

`consecutive_fold` combines $\lfloor n/k\rfloor$ full tiles of width
$k>0$ and the final piece of length $n\bmod k$. A zero-length tail
contributes the identity. The residue-class version uses the exact
length $\lfloor n/k\rfloor+[r<n\bmod k]$ for $0\le r<k$.
`disjoint_retiling` proves that every index in $[0,n)$ occurs exactly
once. Applying the affine term map gives `residue_fold` even when two
indices produce the same factor value.

`authentic_clip_from_classes` connects this result to the previous
smaller-factor ledger. For any clip $[lo,hi)$, given each exact class
product for first term $a+d\,lo$ and length $hi-lo$, its checked fold
satisfies that ledger's exact clip authenticity equation. This reduces
clip authenticity to exact class receipts. Source authentication and
evaluator correctness remain external.

## Composite-stock denominator contract

Use a modulus $M>1$. With block width $D$, the factorial inversion
requires $\gcd((\lfloor D/2\rfloor)!,M)=1$. For every shift from grid
$0,\ldots,h$ requesting $t>0$ outputs at $\alpha/\lambda+j$, require
$\lambda>0$, $\gcd(|\lambda|,M)=1$, and

$$
\gcd(|\alpha+\lambda(j-i)|,M)=1
\qquad(0\le j<t,\quad 0\le i\le h).
$$

The right-shift parameters in the pinned source are
$(\alpha,\lambda)=(h,D)$. The extra left shift uses $(h+1,1)$.
An empty output needs no shift divisions.

`Shift.mem_batch_iff` proves that the signed batch
$\alpha+\lambda(s-h)$, $0\le s<h+t$, represents exactly those
differences. `units_iff_one_gcd` proves that the gcd with the fold of all
listed absolute denominators and factorial factors is one exactly when
each individual gcd is one. `units_of_divisor_floor` proves the
sufficient nonzero and strict-size criterion given a lower bound on
nontrivial divisors of $M$.

The formal scope is the arithmetic premises for division and the
exact fold. Lagrange evaluation, packed convolution, and the compiled
engine remain external. Whole-window $j=9$ exclusion remains conditional.

## Controls

- Modulo $143=11\cdot13$, factors 1 through 10 have product 32.
  The four residue classes have lengths $(3,3,2,2)$ and products
  $(45,120,21,32)$. Consecutive lengths $(4,4,2)$ also give 32.
- Extending to 11 factors and omitting only index 10 leaves the apparent
  unit 32. The true product is 66 with gcd 11. The declared full clip
  with residue 32 fails authenticity even though its coverage/gcd
  report is true.
- The same illustrative shift schedule has all units mod 143.
  Modulo 65, the factorial and scale are units but denominator 10
  has gcd 5. Another closed check verifies the published prefix tile
  lengths from its stated count.

## Pins and replay

The C++ source reference is from head
`71b9bf73d04458f783ba9549efe8ff7236ca5084`. The SHA-256 of
`fast_progression.cpp` is
`f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608`.
[PR #2957 published source](https://github.com/Samsen879/a303656/pull/2957/files)

The unchanged `IntervalChain`, `ModularFold`, and `ProgressionExclusion`
modules are from the previous Lean bundle with SHA-256
`23ce4d94c9f458b69514daa7604393cb02828da14d9cb1d221b9f142716989f7`.

Use `bash replay.sh` with Lean 4.28.0 on PATH or set `LEAN` explicitly.
The release archive used in the replay had SHA-256
`ceb3a3f844f7aebf63245e2b51c28d5b0ed38942c19f93cf3febd520302160bd`.
[Official Lean 4.28.0 Linux archive](https://github.com/leanprover/lean4/releases/download/v4.28.0/lean-4.28.0-linux.tar.zst)

The script verifies source hashes, compiles in a fresh directory, and
audits 22 declarations against the standard kernel axiom allowlist.
