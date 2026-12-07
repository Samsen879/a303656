# End-to-end run budget

The guards were set before the 10⁹ run. Required limits were 45 minutes
wall, 8 GiB aggregate RSS, and 8 GiB workspace files.

The 10⁸ measured ingestion, sorting, aggregation, and serialization took
4.346 s wall and 4.782 CPU s. Its independent checker took 3.591 s wall
and 3.670 CPU s. Scaling production by 15 for the tenfold cutoff and
sorting and scaling verification by 13 gave 112 s wall and 120 CPU s.
Allowing another 314 s for an uncached exact-prefix replay and time for
startup and verification yielded an estimate below 9 minutes wall and
CPU. Scaling benchmark RSS tenfold gave 616 MiB. Scaling compressed
output twelvefold and adding the existing workspace yielded less than
1 GiB of workspace files.

The production driver reserves 4 GiB against a pre-run workspace and
scratch measurement of at most 4 GiB. The aggregator rejects more than
35 million rows. Two profile records and at most one joint record per
input row total at most 52 bytes per input row before compression.
Class corrections add at most 720,400 bytes. Even allowing twice that
uncompressed bound for gzip overhead, plus manifests and file rounding,
the total fits the 4 GiB reservation. Kernel TSV is carried over pipes.

Address-space limits are 512 MiB for the driver, 4 GiB for aggregation,
and 128 MiB for one kernel process at a time. Verification ran afterward
with a 1 GiB address-space limit. The 10⁹ command had a 715 s timeout with
a 5 s termination grace, and no phase reached its limit.

| Cutoff | Inert primes | Production wall / CPU s | Checker wall / CPU s | Sampled production aggregate RSS, bytes | Output bytes |
| --- | ---: | ---: | ---: | ---: | ---: |
| 10⁷ | 332397 | 0.471 / 0.636 | 3.861 / 3.935 | 23465984 | 1754338 |
| 10⁸ | 2880949 | 4.346 / 4.782 | 3.591 / 3.670 | 64573440 | 12043664 |
| 10⁹ | 25424041 | 41.647 / 44.296 | 26.585 / 26.614 | 425242624 | 87517071 |

At 10⁹ the pre-run workspace and scratch files occupied 624,780,440
apparent bytes. Adding the retained output gives 712,297,511 bytes.
The two sequential phases took 68.232 s wall and 70.910 CPU s. The
shared exact-prefix recomputation took 314.067 s wall and 314.158 CPU s
once before the 10⁷ benchmark.
