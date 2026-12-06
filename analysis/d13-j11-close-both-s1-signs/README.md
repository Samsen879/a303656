# Complete original j=11, s=1 two-sign certificate

This is the original fixed-U, low-s qp3 phase, on frozen main
`21ca85cc4eb2058ea165ceedabeb60425532a54d`. The two sign windows have
1,778 closed clips each. The paired bitset and the quotient wheel agree
on terminal address bytes, masks and per-mask products before any clip
is committed. The only necessary stock in both windows is the original
block 31, by the factor-support cover proof in [#2764](https://github.com/Samsen879/a303656/pull/2764).
The certificate confirms complete coverage and unit stock gcd for both
signs. No other original phase follows from this exclusion.

| Signed window | Complete clips | Terminals | Whole stock gcd |
| --- | ---: | ---: | ---: |
| (1,1) | 1,778 | 310,876,106 | 1 |
| (1,17) | 1,778 | 310,870,792 | 1 |

With #2764, #2766 and #2771 this completes the 74 original signed j=11
windows, of which five were inherited empty windows. This does not
settle all fixed-U branches or the A303656 conjecture.

## Replay

Use the exact [native source](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window),
[rank and wheel source](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover),
and [resumable command parser, workers and merger](https://github.com/Samsen879/a303656/tree/2a4026858f64a70815dd7cc30d2b08644bd3c13c/analysis/d13-j11-four-window-resumable-dual-exclusion).
In the following example, `native`, `budget` and `batch` are paths
from those immutable commits, with `batch` the path to `j11_batch.py`.

```sh
sha256sum -c SHA256SUMS
(cd "$native" && sha256sum -c SHA256SUMS)
(cd "$budget" && sha256sum -c SHA256SUMS)
(cd "$(dirname "$batch")" && sha256sum -c SHA256SUMS)
python3 -IB verify_full_s1.py --budget "$budget" --batch "$batch"
c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o legacy
c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o packed
c++ -O3 -std=c++17 "$budget/quotient_wheel.cpp" -lgmpxx -lgmp -o wheel
```

The arithmetic requires LP64 Linux, Python 3.10+, GMP development
headers and C++17. For each sign the recommended exact index ranges are
`[0,100),[100,200),...,[1600,1700),[1700,1778)`. For example:

```sh
timeout 360 python3 -IB "$batch" --budget "$budget" run plan.json spool_A \
  --native "$native" --legacy ./legacy --packed ./packed --wheel ./wheel \
  --seconds 330 --shard 1:17:0:100
```

Both signs use the same input plan. Run disjoint ranges, select any
separate directories for parallel workers, and resume a partial range
with its same spool. The full arithmetic is not done by the short
summary check; that is checked by regenerating all clips and then
running the full independent merge:

```sh
python3 -IB verify_full_s1.py --budget "$budget" --batch "$batch" \
  --spools spool_A spool_B
```

Pass every actual spool directory after `--spools`. This independently
folds every input clip and compares the resulting canonical receipt
byte for byte to the pinned `merged.json`. Omitting one clip cannot
produce a whole-window proof. Keep assertions enabled in all runs.
