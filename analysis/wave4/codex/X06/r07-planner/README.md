# R07 exact pair work-unit planner

Panel and tooling work for §9.1 and D-ARITH, based on integration
`d7137e2d73ed3a220609cf0b772f806b5f8b6bc3`. The planner uses the existing
1,632-row inert prefix through (p=30,000) from
[X00 periods](../../X00/periods_10000000.tsv). It processes metadata for all
8,160 same-top unordered pairs in that prefix and evaluates only three small
validation pairs. No new period supply is generated. The method follows the
scope of the [G1 miniature](../../../gates/G1-revision/README.md#91--独立推导测试成本与阻断);
the carry-free convolution uses the same exact counting principle as
[R06 fixed N=3465](../../../rounds/R06/X06/VERIFICATION.md#x03-fixed-default-n3465).
Neither earlier result is extended here.

## Finite partition

Work is keyed by top-prime band, the ceiling-log2 of the larger of the two
native torus volumes, and ceiling-log2 of the shared lower quotient area
D = d₃d₅. Strip the full top-primary powers before taking the two axis
gcds. The plan emits those bucket keys, the pair counts, work-proxy sums,
deferred counts and exact conservative Haar and schedule C sums. Proxy
scores guide partitioning and are separate from CPU, memory and wall limits.

| Top prime | Pairs | D = 1 | Under proxy | Deferred | Schedule C pair bound, outward |
|---|---:|---:|---:|---:|---:|
| 31 < ℓ ≤ 100 | 2,898 | 1,733 | 650 | 2,248 | 0.010255078 |
| 100 < ℓ ≤ 300 | 1,552 | 1,129 | 575 | 977 | 0.001652848 |
| 300 < ℓ ≤ 1,000 | 368 | 291 | 131 | 237 | 0.000132061 |

The three outward endpoints sum to **0.012039987** for the **ordered
pair term on this fixed small panel**. For each unordered pair, the
planner first bounds the projection dot product by the minimum of:
`f_p f_q`, `f_p min(h_q/d₃, k_q/d₅)`, and the swapped bound, where
`f_p = min(h_p, k_p)`. These bounds follow from one point per row or column
of each native fibre. Convert to Haar by `D/(h_p k_p h_q k_q)`, then apply
`2I(J_p ∪ J_q) / [4δℓ(1 − δℓ)]`. The inflation
product charges each lower prime once; the factor 2 counts both
orientations. Omitting the diagonal or missing larger-prime pairs is not
valid for a full old-set bound. This finite pair subtotal gives an
auditable work order for the requested band.

## Exact pruning and fallback

For a fixed native prime, multiply its target by a generator of the
intersection of its two cyclic power groups. Each target orbit translates
the fibre, so use one representative per nonempty orbit. Zero target
has a singleton orbit, and an empty fibre contributes zero. On the
shared quotient, the projected translation steps for the two primes
generate a subgroup `S`. All feasible relative shifts lie in `S`,
and every element of `S` is attained.

An allowed shift cannot move a count between different cosets of `S`.
Within each coset, pairing the two sorted count lists (with implicit
zero padding) bounds every shifted dot product by the rearrangement
inequality. Integer Cauchy–Schwarz and total-count times peak-count
are also upper bounds there. Sum the per-coset minima. Skip a
representative pair only if this certified upper bound is at most the
incumbent achieved **for that same prime pair and parity**. The fixture
with points ((0,0)), ((0,1)) and horizontal shifts proves why
unrestricted shifts can produce a spurious value: the feasible product
is 0 and the unrestricted product is 6.

The initial orbit-wide method admitted 101 of 8,160 pairs below the
250,000 proxy and only 9 inside the requested band. The second method
uses an exact separation when D = 1: the largest attainable product
is the product of two independently attainable marginal maxima. There
are 4,539 such pairs overall, including 3,153 within the band. The
marginals use carry-free packed cyclic convolution, or a closed form
when both orders equal ((p-1)/2). For the closed form on inert primes, expand the two signed character
indicators over x≠0,z. The cross sum χ(x)χ(z−x) is 1 for z≠0 since
χ(−1)=−1. The resulting nonzero count for signs (s,t) is
((p-2-(s+t)χ(z)+st)/4); zero has ((p-1)/2) points for opposite
signs and zero otherwise. The maximum is ((p+1)/4) for equal signs
and ((p-1)/2) for opposite signs. The fixture (83,739) at top 41
independently checks one side of each type.

This admits 1,949 pairs into 357 proxy-sized shards across all bands,
including 1,356 pairs in the requested band. These are **planned**
work units. Even after separation, all 1,665 nontrivial
quotient pairs in the requested band remain above the proxy. That
concentration is a concrete obstacle for a full §9.1 replay under current
limits. No full replay was launched.

## Interfaces

[planner.py](code/planner.py) has three subcommands:

- `plan PREFIX.tsv [--limit 250000]` builds a deterministic JSON plan
  from the exact header and sorted prefix ending at the original
  p ≤ 30,000 bound. It emits scheduled shards, explicit deferred pairs
  and bucket summaries. The numeric proxy is calibrated only as a planning
  ceiling, so every scheduled job still requires a resource-bounded runner.
- `work PLAN.json SHARD_NUMBER` accepts a zero-based shard and emits a
  single JSON receipt with plan SHA-256 and exact four-parity integer
  maxima per pair. Each shard reads the same immutable plan, has no
  cross-shard incumbent, and can finish in any order. Run one shard per
  bounded invocation. A limit exit leaves the shard missing.
- `merge PLAN.json RECEIPTS.jsonl` verifies plan and shard identities,
  expected pair order, numeric ranges and completeness of scheduled
  receipts. It sums exact rationals, in both unordered Haar and ordered
  schedule C units. It reports an incomplete panel if any pairs were
  deferred. Receipt validation assumes the worker outputs came from a
  checked run; it is not a proof that an arbitrary JSON result is exact.

## Replay receipts

The source TSV SHA-256 is
`7c94c7a797a83574c09f9a090661590589db394baa9396d492583bee33eefc69`.
The extracted 46,966-byte prefix (header plus first 1,632 data rows)
is `297d8e9547c94a5468965caeb4100d96f30fe6303c2b6031abc2ee9602445332`.
The canonical final plan is
`df7b875c9184bbd0908925396b1925016267f607406efdb2a55705222d95647a`.
The [JSONL](REPLAY.jsonl) stores actual commands, input pins, image digest,
UTC starts, measured elapsed time, exits and output. Each invocation used
the frozen X06 runner with 128 MiB, 5 CPU seconds, 20 wall seconds,
and no network, credentials or host mounts. The verification runs fit the
30-minute phase. No author verifier ran.

```sh
d=analysis/wave4/codex/X06/r07-planner
python3 -I "$d/replay.py" controls
python3 -I "$d/replay.py" inventory
```

Final controls exited 0 in 3.618 s and matched the independent native
oracle for (43,127) and (7,19), plus direct fibre enumeration for
(83,739). Negative controls reject unattainable shifts as evidence and
missing, duplicate, wrong-plan or out-of-range receipts. Final inventory
exited 0 in 2.913 s and accounted for all 8,160 pairs. Neither receipt
certifies a production shard runtime. The full envelope, broader pools,
both quarantined jobs and conjecture-level conclusions remain outside
this work.
