# Exact owner-33 floor propagation

This flat replay reads the published metadata at #3285 head
`d92dd047874722ffc07c0d06e0152343e672473d` and #3287 head
`4b7681f8d1b82c528b8fa040fd1d90e58f77afed`. The reduced
owner-33 stock is identified by the lowercase hexadecimal SHA-256
`9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878`.

For the original fixed-receiver state 191, j=1, signed key (222241,1),
the inclusive cap is pq ≤ 629284043240904691815553. Its floor square
root is 793274254744. It is strictly below 800000008705 squared. The
independent PrimeFloorCaps module therefore excludes this allocation
when both prime factors belong to the same reduced owner-33 stock and
the published floor is supplied. The proof permits p=q.

For the original fixed-U, j=9, high-s, p3-only three-factor chart, one
owner-33 occurrence raises the product floor to
800000008705 * 296728550909^2. With the exact equality e=p3*s*u and the
closed upper bound on e, Lean derives s ≤ 1583395. The source chart
requires the strict lower cutoff s > 1588372.

The packed ledger stores 485 exact keys using six bits per owner
occurrence, one tag bit and the remaining bits for s. The extractor
reconstructs and checks the four row commitments and all 11 inherited
transition commitments from the published keys only. Lean checks
uniqueness and the exact status counts, then proves
new_marker_excluded for every newly marked key. There were 161
earlier exclusions, 113 new ones and 211 survivors. Exactly 52 of the
earlier exclusions and all 113 new exclusions contain owner 33.

The source has to supply the witness-to-allocation implication, including
the correct owner assignment, prime divisor membership and the exact
quotient-to-height relation. The independently established prime floor
for the specific reduced stock is a premise here, as are the earlier
exclusions and the completeness of the source inventory. Successful
replay checks mathematical propagation, key identity and partition
arithmetic. It performs no stock product, primality search or native
enumeration.

[Floor and signed pair cap](https://github.com/Samsen879/a303656/blob/d92dd047874722ffc07c0d06e0152343e672473d/analysis/d13-complete-reduced-owner33-prime-floor/PROOF.md) · [Published 485-row ledger](https://github.com/Samsen879/a303656/blob/4b7681f8d1b82c528b8fa040fd1d90e58f77afed/analysis/d13_p3_owner33_floor_ledger_reconciliation/P3-OWNER33-LEDGER.receipt.json)

## Cold replay

From this flat directory, use Python 3.9+ and Lean 4.28.0 Std.

~~~sh
bash replay.sh
~~~

An optional argument supplies the Lean binary. The script checks all
hashes and regenerates the packed source byte-for-byte before compiling it.
