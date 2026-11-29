# Independent exact fifth-lift census for three original sextic strata

The replay freezes the original 11-adic sextic evaluator and catalog (zero-based indices below), twist=1, constants (1740,1722,1688,1362), and the original first-nonzero-coordinate gauge. All parent points are canonical mod 121, and every count concerns original coordinate vectors rather than reduced parameters alone.

| Catalog index | Parents extend to 11³ | Parents extend to 11⁴ | Parents extend to 11⁵ | Total 11⁵ vectors |
|---:|---:|---:|---:|---:|
| 1 | 14,641 | 231 | 132 | 4,902,225,124,438,202 |
| 22 | 29,161 | 462 | 264 | 1,186,338,480,114,044,884 |
| 76 | 1,771,561 | 3,761 | 1,332 | 88,135,809,253,478,853,436,812 |

The C evaluator implements exactly the frozen twist=1 equations and is checked against the original Python evaluator at each modulus. From step differences of the original equations the driver constructs a specified Jacobian chart, both kernels and the quadratic/cubic lifts; it does not call the Pro or earlier fifth-gate implementations. After selecting a fourth point with the original right side, it reconstructs the fifth projected polynomial directly from finite differences on its degree-two interpolation grid. Its common quadratic radical is removed only after checking the residual affine system along it. Counting accounts for the kernel sizes at both later levels and restores multiplicities. It checks exact hash agreements on complete ordered parent sets and every [parent, rank, number of fifth lifts] record, not just the sums.

```bash
cc -O3 -std=c99 -Wall -Wextra -Werror -fPIC -shared native.c -o native.so
python3 -B replay.py frozen ./native.so
python3 -B replay.py frozen ./native.so --emit-json > replay.jsonl
```

Use Python 3.8+ and assertions enabled. To run one stratum append its index. The optional export contains each full canonical parent set and its records. Digests use compact ASCII JSON with one terminal LF. Frozen evaluator and catalog are byte-pinned from [the #176 snapshot](https://github.com/Samsen879/a303656/tree/f471083d8140365bd7d646ba78560b90a05fd41c/analysis/r8_hensel_translation_quotient), with its original MIT license; gauge pinned to [the #179 snapshot](https://github.com/Samsen879/a303656/blob/70d00a1bd32f2ef69ccc2968a6b5770ab30fbfd6/analysis/r8_fourth_lift_cubic/native_probe.py). The six hash assertions are pinned in the driver. This is independent finite confirmation of three strata only; it does not map B2328, count all sixth lifts, or prove an integer solution. The separate [#202](https://github.com/Samsen879/a303656/pull/202) treats two native sixth-level branches.
