# X01 · INC-CENSUS · Trace census v1

Input commit `52259f511eb1e1323778904c00b9b1cd2ab67e4b` on
`wave4/integration`. X00 Part 1 was merged in #3815; its task branch tip
was `bd7c09f32e5791f3fe18c0a0a72ca10a2dce42b2`. The X00 `fibrekit.py`
and regression suite have Git blobs
`bcba5e6aec8700fd8195ba85ee24e2e914dba92b` and
`ba643dc83908065bc2a9915a811007b615448217`. The INC-CENSUS target comes from
`targets.json` blob `808efa7cb7eec97a77ba0414fd8933c404d9e8fc`.
Bounds follow the [frozen dossier](../../_seed/01_PROBLEM_DOSSIER.md)
and [Wave 3 L1](../../../wave3/L1/REPORT.md), blob
`cc4424653dea04bf5374258f7f926f9df4e60116`. The
[task definition](../../_seed/codex/X01_trace_census.md) has blob
`0a2b0838bfd373b6ae36f49c59b8e7999fb6c095`.
[SUMMARY.md](SUMMARY.md) gives the finite results.

## Reproduce

From the repository root, run:

```sh
bash analysis/wave4/codex/X01/verify.sh
```

This checks the manifest, rebuilds the C++ enumerator, replays the three
ranges, runs the independent fibrekit check and table audit, and compares
the five outputs byte for byte. Compiler, Python, and compression versions
are in [tool_versions.json](tool_versions.json). The sampling work is
checkpointed by prime range and has a 90-minute wall-clock cap. A bound
violation stops the run and preserves a witness file.

## Counting and table formats

Class IDs 0 through 3 correspond to `(0,0), (0,1), (1,0), (1,1)`.
The field generator `g` is the least primitive root modulo `p`.
Put `P=p−1`, `A_order=ell^e`, `B_order=ell^f`, `m=P/A_order`,
and `n=P/B_order`. Two wide cosets are equal exactly when their
exponent indices agree modulo `gcd(m,n)`.

- **census_full.csv** counts every lower state and target, including
  zero multiplicities. At target 1, each `x∈F_p∖{0,1}` contributes once
  to the key `(log_g(x) mod m, log_g(1−x) mod n)`. Multiplying both
  coordinates by `z≠0` translates both indices by `log_g(z)` without
  changing the incidence. With `d_x=P/h3`, `d_y=P/h5`, and class
  `(c_x,c_y)`, the compatible shifts `s=log_g(z)` satisfy
  `i+s≡c_x log_g(3) mod d_x` and `j+s≡c_y log_g(5) mod d_y`.
  There are either zero shifts or `P/lcm(d_x,d_y)`. At zero target
  the trace is `min(A_order,B_order)` exactly when
  `j−i≡P/2 mod gcd(m,n)`, and zero otherwise.
- **equalities.csv.gz** records every applicable nonzero equality as
  `(bound,p,class,ell,i,j,orbitsize,N,lhs,rhs)`. To expand a row,
  take every compatible shift above. Its target is `g^s`; its two
  slice indices are `(i+s) mod m` and `(j+s) mod n`. The zero-target
  L4 cases are given by the explicit congruence above. Rows for
  different bounds can refer to the same case.
- **census_sampled.csv** groups 2,000 draws with replacement independently
  per prime, class and coordinate, by `(N_zero,max_N_nonzero)`.
  Each lower coset index is drawn uniformly from the allowed arithmetic
  progression. The maximum over all targets in a drawn state is the
  larger of the two columns. For a drawn difference `delta` modulo
  `gcd(m,n)`, each ratio `r=y/x` with that discrete-log residue
  contributes to exactly one normalized pair through
  `x=1/(1+r)`, `y=r/(1+r)` for `r≠−1`. Counting these pairs gives
  the exact nonzero maximum for the draw. The seed is set per prime,
  support primes are visited in increasing order, and each draw takes
  the first coordinate before the second.
- **equidist.csv** gives the maximum over nonempty fibres of
  `max_bucket_count × U × V / fibre_size` and a witness target.
  `U,V` are the products of the selected primary orders. The
  buckets are `(a mod U,b mod V)`, so there are `U×V` buckets
  including the empty ones. `second_ell=0` denotes a single prime.
  Multiplication by an element of the common subgroup translates
  the exponents and permutes these buckets. The search covers zero and
  one target per coset of that subgroup.
- **violations.txt** records the bound checks for all full states and
  every sampled state, for all applicable targets. The Wronskian
  indicator uses `z∈uH`. L4 applies to equal prime orders, SC also
  applies to equal odd prime-power orders, and the stronger Wronskian
  inequality applies to equal prime orders in the same coset with
  `4M<p`.

The independent checker groups the actual points returned by
`fibrekit.fibre` to compare every histogram and its maxima through
`p≤2000`. It checks equidistribution by visiting every target through
`p≤113`, checks four native slices through `fibrekit.slice_count`,
and compares the ordered L1 examples and three L4 maxima to the frozen
regression values. The adverse examples exercise index two, the scaled
coset indicator, and exact Wronskian equality at index six.

```text
=== TASK CARD ===
Task: X01 · Trace census v1 (INC-CENSUS)
Result (one sentence): The exhaustive and sampled trace census found zero violations of the registered bounds in their applicable cases.
Exact scope computed or checked: Exhaustive p ≤ 10,000, 785,880,000 draws for 10,000 < p ≤ 1,000,000, and one- and two-prime equidistribution through p ≤ 20,000, all on inert primes.
Certificates and independent checks: Complete histograms, a lossless equality catalogue, frozen L1 adverse controls, the L4 golden maxima, independent fibrekit replay of 1,136 complete histograms and their maxima through p ≤ 2,000, and a table coverage audit.
Mismatches / failures / UNKNOWN items: No mismatch or bound violation. Above p = 10,000 the lower states are sampled. The v1 computation covers the frozen bounds; later lane-A bounds require an on-demand rerun.
How to verify (one command): bash analysis/wave4/codex/X01/verify.sh
Cost (wall clock, peak memory): 301.93 s for generation with four workers, 170,516 KiB peak RSS for the largest child process. Independent replay took about 458 s with observed peak RSS of about 257,000 KiB.
Out-of-scope leads (at most 3 lines): None.
=== END CARD ===
```
