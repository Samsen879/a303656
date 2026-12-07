# HEAD-DATA production format

Each cutoff directory has a mass summary and a manifest. The manifest's
input receipts refer to the exact bytes of pinned X00 kernel TSV, including
the header once per inclusive 10,000,000-integer shard. Those raw streams
are reproducible from the kernel and are consumed through a pipe.

Binary outputs are concatenations of fixed-size little-endian records
inside gzip streams. File suffixes are `floor(k / 50000000)`. Cuts on
input primes and shards on output round indices are independent.

| File prefix | Record format (Python struct syntax) | Fields |
| --- | --- | --- |
| `top-profile`, `top_pp-profile` | `<IIQI` | `k, n, L00, width00` |
| `top-classes`, `top_pp-classes` | `<IQIQIQI` | `k, L01, width01, L10, width10, L11, width11` |
| `joint` | `<III` | `top, floor(log2(H)), count` |

A missing class record means that all four class intervals are equal at
that round. Each interval is `[L, L+width] / 10^18`. The profile
`k*M_c(k)` is represented by multiplication of both integer endpoints by
`k`. The CSV decoder emits the original and multiplied endpoints. Rows
within each order are sorted by `k`, and joint rows are sorted by
`(top, j)`. All population and histogram counts are exact integers.

At each prime the exact rational maximum weight is available through
200,000 from the four integer maxima in `exact_prefix.tsv` divided by
`h3*h5`. The weight for every larger prime is the crude upper bound
`1/H`. For each weight the lower integer is the floor at scale `10^18`
and the upper integer is the ceiling. These bounds can be added exactly.
For the square, both endpoints are nonnegative, so squaring preserves
their order. The squared endpoints are divided by the scale and rounded
outward before summing. Tail cutoffs are strict. They refer to `k` in
the indicated coordinate order.

The reported enclosures account for integer rounding in the finite hybrid
measurements. The crude upper bounds enter as stipulated weights in those
measurements. The tables do not estimate the gap between those bounds and
the true fibre weights above the cutoff.
