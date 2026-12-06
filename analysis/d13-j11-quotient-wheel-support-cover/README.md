# Original D=13 fixed-U low-s qp3 j=11 workload

The fixed main is `21ca85cc4eb2058ea165ceedabeb60425532a54d`.
All 74 signed j=11 windows have exact endpoint and work counts.
The whole phase is ranked through all original square gates. Only the
ten predeclared bounded controls receive terminal products in this
replay. The two nonempty controls that are complete windows are
`(40801,1)` and `(1326817,1)`. See [PROOF.md](PROOF.md) for the
divisor criterion, arithmetic scope and performance data.

For the native input directory, use the [exact #2757 source tree](https://github.com/Samsen879/a303656/tree/1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10/analysis/d13-complete-j12-dual-window), keeping its directory structure and all files. The j=11 adapter pins its native Python source, uses its two original frozen inputs, and uses its prior plan receipt for the common nonsquare control. The input files are not duplicated in this PR. Only the
reusable native definitions execute, with phase 11 selected before
window construction. The j=12 scan entry point is outside that slice.

## Offline replay

Run from this directory on LP64 Linux with Python 3.10+, C++17 and
GMP headers. Compile with `-mpopcnt` on x86 processors that support it
to reproduce the measured configuration. The arithmetic also works
without this flag.

```sh
sha256sum -c SHA256SUMS
native=/absolute/path/to/analysis/d13-complete-j12-dual-window
(cd "$native" && sha256sum -c SHA256SUMS)
c++ -O3 -std=c++17 "$native/fast_progression.cpp" -lgmpxx -lgmp -o legacy
c++ -O3 -std=c++17 "$native/packed_binary.cpp" -lgmpxx -lgmp -o packed
c++ -O3 -std=c++17 "$native/wheel_binary.cpp" -lgmpxx -lgmp -o wheel4
c++ -O3 -mpopcnt -std=c++17 quotient_wheel.cpp -lgmpxx -lgmp -o wheel6
timeout 200 python3 -IB verify_j11_budget.py "$native" ./legacy ./packed ./wheel4 ./wheel6 \
  --expect exact.json --out replay
```

The expected deterministic output includes

```text
J11_RANK_CAP 698976 2268259 1796461128
J11_TERMINAL_RANK 783068071 1569236 689971382
J11_PLAN 74 4472 [17543548416024, 44114137555, 4615229799, 68536676448] [(61, 79, 89, 47, 31, 37, 23, 41)]
J11_EXACT_SHA 5c5c56c0a47667ddd36ce32460e1443bd13d1fdfb87d5799c6b85bac73c1f7f2
```

`replay/metrics.json` records local timings. `MEASURED_*.json` record
the original bench runs, with timings kept out of the exact receipt.

## Native pins

| Input | SHA-256 |
|---|---|
| #2757 source ZIP | `9d9507c9d3fe5f4c9a11aa4c5c644d39b02ed92101ac9f1b3bc27a999a47da75` |
| #2757 `verify_qp3_j12_full.py` | `47707411375aa5ff717852354758957cabe6366a5413e6138dc6919bc2d64cd6` |
| Original caps ZIP | `0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957` |
| Original cross-phase receipt after XZ decompression | `82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034` |
| Original j=12 plan receipt | `1b81ef564b7d27998ca32710f973cd8ef5787eb5c9dad9c844ab151dacef07e2` |
| j=11 exact receipt | `5c5c56c0a47667ddd36ce32460e1443bd13d1fdfb87d5799c6b85bac73c1f7f2` |
