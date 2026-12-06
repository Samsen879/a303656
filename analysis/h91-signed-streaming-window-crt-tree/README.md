# Streaming signed CRT tree for exact finite H91 exclusion windows

The same CRT tree can certify the \(10^{12}\)-length count without storing a positive cover. Its working memory depends on the signed-cylinder ledger and recursion depth. Its running time can still be large. The wrapper is verified against pinned bytes. Root replayed the complete offset query, an original Pell control, and both certified long-window cutoffs. The full 10^12 tree is not required for the independently verified #1471 exact count.

| Window | Finite-panel exclusions | Survivors | Exact-count source |
|---|---:|---:|---|
| \([1000001234567,1000101234567)\) | 11,939,351 | 88,060,649 | Prior offset tree replay |
| \([0,10^{12})\) | 119,394,004,187 | 880,605,995,813 | Prior positive-cover certificate [#1471](https://github.com/Samsen879/a303656/pull/1471) |

### Source-pinned replay

Use `moments.py` and `verify.py` from the immutable [#1463 commit `4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3`](https://github.com/Samsen879/a303656/tree/4de20d15c9c4c9dfbfbff4ab8b3d969a84da50e3/analysis/h91-split-nonsplit-weighted-window). The wrapper checks the raw SHA-256 of both files before rewriting the prefix.

Export the existing, verified `roots_log` with `json.dump(roots_log, file)` from its replay namespace. I found the published source and digest but no serialized copy of that ledger in the available workspace. The wrapper requires this export and performs no prime sweep. It recomputes the first lifts and all window-dependent parity tails from the original Pell evaluator.

```bash
python3 crt_tree.py offset roots.json moments.py verify.py exact
python3 crt_tree.py long   roots.json moments.py verify.py 1
python3 crt_tree.py long   roots.json moments.py verify.py 2
```

Save the following as `crt_tree.py`.


The included `roots.json` was independently regenerated from #1463. Pinned source files must be kept byte exact. Offset exact survivors 88060649, hence exact exclusions 11939351. Long cut-2 survivors [880599052452,880820941835]; #1471 separately proves the exact long result. No all-prime or density claim.
