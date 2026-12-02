# Resumable paired D=13 fixed-U low-s qp3 j=11 batch

This package covers four additional nonempty original signed windows.
The fixed main remains 21ca85cc4eb2058ea165ceedabeb60425532a54d.
The native axes, signed height endpoints, six-bit labels, all original
square gates, residual stocks and exact whole-window ranks come from
the sealed j=11 planner. The paired run replays the original seven-row
anchors 1694572635 and 337744603 and the genuine nonsquare control.

| Window (s, sign) | Complete clips | Terminal addresses | Cover blocks | Modulus bits | Whole gcd |
|---|---:|---:|---|---:|---:|
| (1649, 1) | 2 | 235,554 | 31 | 3,635 | 1 |
| (3281, 17) | 9 | 1,657,562 | 29, 30, 31, 35 | 27,876 | 1 |
| (6529, 1) | 4 | 665,427 | 29, 32 | 4,569 | 1 |
| (13073, 17) | 3 | 415,521 | 29, 30, 31, 32, 33, 35 | 35,505 | 1 |

All 18 clips matched byte for byte between the original bitset and the
quotient wheel. The engines also matched exact modular products for each
mask. The total is 2,974,064 terminal addresses. The planner, three
worker invocations and independent merges took 66 seconds end to end.
The maximum sum of separate parent and child peak RSS values was
109,144 KiB, or 106.59 MiB, on these invocations. The two nonempty
windows completed in the preceding benchmark were left outside the
new plan. There are 63 remaining nonempty original j=11 windows
without a whole-window exclusion from these two packages.

## Receipt and exact coverage

A plan embeds complete pinned rows for the selected windows, the exact
residual blocks, and both the native source and rank receipt identifiers.
A worker reconstructs the native projection in both CRT directions,
checks the graph cover against the literal order and height data, and
processes the closed interval for each selected index. The half-open
range in a shard command refers to indices of these complete clips.
It never changes native endpoints.

Writing a clip is a single atomic, no-replace operation after the
engines agree. A receipt binds the plan, window, clip, index interval,
physical u and e endpoints, both terminal stream hashes, exact mask
atoms and the reduced product. A retry validates receipts at the same
clip keys and skips the complete ones. Timing files are separate.

The merge uses Python standard library only. It independently checks
both pins, each clip's commitment, exact endpoints, per-mask atoms and
stock gcd. It deduplicates identical clip receipts across spools and
rejects conflicts. It checks the sum of each work counter and each
terminal mask count against the pinned whole-window rank. A complete
window requires every clip. Missing clips produce an open window with
no whole-window gcd. A nonunit complete product requires localization
and does not certify exclusion.

The product modulus is the product of the stocks in the window's
certified cover of eligible factor allocations. Every true residual
divisor uses one or two primes and has at least one prime in that
cover, so a unit gcd on the full window excludes such a divisor.
The fourth window uses all six residual blocks. The pinned planner
proves the order and prime-size conditions underlying the cover.

## Regenerate and merge the original four-window batch

Use LP64 Linux, C++17, GMP headers and Python 3.10 or newer, with assertions
enabled. Use the exact [j11 budget tree](https://github.com/Samsen879/a303656/tree/53015971658d58a76467f0e4267e84a3b6ebfea0/analysis/d13-j11-quotient-wheel-support-cover)
and [native j12 source tree](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window).
This PR does not duplicate these source inputs, or the regenerable raw clip files.

```sh
sha256sum -c SHA256SUMS
budget=/absolute/path/to/analysis/d13-j11-quotient-wheel-support-cover
native=/absolute/path/to/analysis/d13-complete-j12-dual-window
(cd "$budget" && sha256sum -c SHA256SUMS)
(cd "$native" && sha256sum -c SHA256SUMS)
c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o legacy
c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o packed
c++ -O3 -std=c++17 "$budget/quotient_wheel.cpp" -lgmpxx -lgmp -o wheel
timeout 240 python3 -IB j11_batch.py --budget "$budget" run plan.json cold_spool --native "$native" --legacy ./legacy --packed ./packed --wheel ./wheel --seconds 220
python3 -IB j11_batch.py --budget "$budget" merge plan.json cold_spool --out merged.replay.json
cmp merged.json merged.replay.json
```

The optional `--shard 1649:1:0:1` gives the single clip used in the
partial progress control. Merge after that one clip into a separate file
and compare with `partial.json`. Retrying with the full plan skips the
already verified clip. Use fresh output file names for each merge.

## Plan separate jobs for both s=1 signs

Prepare an independent manifest with the plan subcommand. For example:

    python3 -IB j11_batch.py --budget "$budget" \
      plan s1.json --native "$native" --legacy ./legacy --window 1:1 --window 1:17

Each sign has exactly 1,778 frozen clips and the single block-31 cover.
Partition each into [0,100), [100,200), ..., [1700,1778). Run jobs
such as the one above with s1.json, a separate spool, and
--shard 1:1:0:100 or --shard 1:17:0:100. The 100-clip size is a
planning choice based on the measured clip times. Keep a wall-time
cap on each worker and retry any unfinished half-open range. Use one
worker at a time under the measured memory budget. Merge all job
spools whenever useful. Closure is decided separately for the two
signs only upon complete coverage. Their pinned terminal totals are
310,876,106 and 310,870,792.

## Major pins

    Sealed j=11 input ZIP     0acab91312e4fb7a5622a459c51ac16b94ededa2d67779c8326d502444733008
    Whole j=11 rank receipt   5c5c56c0a47667ddd36ce32460e1443bd13d1fdfb87d5799c6b85bac73c1f7f2
    New plan.json             54f1b2af321278cdf424a681ea047326f449e6e7356fe2562cf5376fe5c95cdc
    New merged.json           c99d4247c43151a766bbbb475e97054fd49cd6026b005763425907d077372e45
