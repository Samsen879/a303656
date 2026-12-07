# X05 · R02 HEAD-DATA production

This directory contains the finite hybrid round masses, profiles, and joint
histograms through 10⁷, 10⁸, and 10⁹. The exact class-weight cutoff is
`p ≤ 200000`. Above it the calculation uses the flagged crude upper
bound `1/H_p` for every class. See [stability.md](stability.md) for the
three-cutoff comparison and [FORMAT.md](FORMAT.md) for the interval and
binary formats.

## Provenance

| Input | Pin |
| --- | --- |
| Integration base | `d96cc6aa99391f99c689f02b1521a75886b8d612` |
| X00 Part 2 kernel commit | `e6d4d4c5e915141a4929bbc687369bef62028d6a` |
| `x00p2_periods.c` SHA-256 | `81cd1a53abab62102f1929864247fbdd130769d14e7f4f99d9e57a29956cdcf4` |
| `x00p2_arithmetic.h` SHA-256 | `6b39b4549cd9bba56af554e70f1f206dddd8c29bcc2ff955448d94a88e213e41` |
| X00 Part 1 10⁷ period TSV SHA-256 | `7c94c7a797a83574c09f9a090661590589db394baa9396d492583bee33eefc69` |
| Original X05 R1 profile SHA-256 | `1daf583940af81ca64ccb5c3ed7964c76152422b255b3672ae79e5e7aa9bfaab` |
| Original X05 R1 joint CSV SHA-256 | `62126a86dd5dca1327ad133f8447d41ca21c0ebf8a0493b3a3698bce24c3c58f` |
| Replayed exact prefix TSV SHA-256 | `7b0fde90bc29bf775463e0ad44f86162f818c70ce84ccb1d76519b8f193c76bb` |

The 10⁷ input stream matched X00 Part 1 byte for byte. All original R1
exact round masses fell within the production intervals, and every R1
joint count matched exactly. The 10⁸ and 10⁹ raw streams match every
input-shard receipt in their shared prefixes. An independent sieve and
reference order computation checks windows straddling the weight cutoff
and near each upper endpoint. The verifier also checks profile masses
and joint bins for the isolated rounds in the upper windows. Decoding
the published files reproduces both interval aggregates and the exact
counts for every cutoff.

## Replay

Build and replay from the repository root on Linux with GNU Make, a C
compiler, C++20, zlib headers, Python 3, and `prlimit`. The run streams
one kernel shard at a time. The replay checks the generated manifest
byte for byte and verifies the decoded results. Select the desired
cutoff as the first argument.

```sh
scratch=$(mktemp -d)
bash analysis/wave4/codex/X05-production/replay.sh 1000000000 "$scratch"
```

To recompute the exact-prefix input from the original R1 routine, use the
pinned NumPy and gmpy2 versions in `tool_versions.json`, then run
`python3 -B analysis/wave4/codex/X05-production/exact_prefix.py "$scratch/exact.tsv"`
and compare it with `exact_prefix.tsv`. To stream a profile or histogram
as CSV from the committed shards, run the decoder with `top`, `top_pp`,
or `joint`.

```sh
python3 -B analysis/wave4/codex/X05-production/read_data.py \
  analysis/wave4/codex/X05-production/1000000000 top_pp
```

For measurements, projections, and resource guards, see [budget.md](budget.md).

=== TASK CARD ===
Task: X05 · R02 HEAD-DATA production
Result (one sentence): Both round orders, the stability comparison, and the joint histograms are complete through 10⁹ for the finite hybrid weights.
Exact scope computed or checked: 332,397, 2,880,949, and 25,424,041 inert primes at 10⁷, 10⁸, and 10⁹; four exact class weights through 200,000 and crude 1/H above it.
Certificates and independent checks: Exact R1 overlap, all input-shard hashes on shared prefixes, independent endpoint sieves and periods, isolated endpoint masses and joint bins, and full interval/count reconstruction from compressed profiles.
Mismatches / failures / UNKNOWN items: No unresolved mismatch or Part 1 blocker. The catalogue extension remains conditional on an A6 card.
How to verify (one command): bash analysis/wave4/codex/X05-production/replay.sh 1000000000 "$(mktemp -d)"
Cost (wall clock, peak memory): 68.232 s production plus checking, 425,242,624 bytes sampled aggregate RSS, 87,517,071 output bytes at 10⁹. Shared prefix recomputation took 314.067 s wall.
Out-of-scope leads (at most 3 lines): None.
=== END CARD ===
