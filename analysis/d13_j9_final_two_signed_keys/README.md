# Final two original D13 j=9 signed keys

The exact #3144 predecessor is
[b3031fab2bbddced4ebc673fb05d6ef6567f410f](https://github.com/Samsen879/a303656/tree/b3031fab2bbddced4ebc673fb05d6ef6567f410f/analysis/d13_j9_post3134_mod227).
Both remaining keys are excluded. This closes the original
74-key low-s signed scope of the fixed-U j=9 ledger.

| Key | Original live addresses | Live bands | Existing-gate remainder | Stock tests | Group gcd |
|---|---:|---:|---:|---:|---:|
| (17,17) | 331,603,620,714,430 | 23 | 6,327 | 6,327 | 1 |
| (1,1) | 1,960,786,626,833,142 | 8 | 37,849 | 8,245 | 1 |

The combined scalar count is 14,572. Every scalar test on the
actual block-31 stock was unit. Both products were independently
reconstructed. The sole additional prime is 239, applied to
(1,1). Its two original square tests accept 52 unit e classes.
The native constants gN, 13H and the two square constants are
185, 134, 207 and 130 modulo 239. Both the direct and cleared
form of that unit test agree. The (17,17) count uses the exact
17-adic depth-one branch and retains the adverse residue u=3,
for which the scaled upper radical gives the nonsquare 14.

For (1,1), each original band has one complete base wheel and
one exact short tail. The 16 chunks have a combined base-result
count of 31,826,154,982. Grouping the two existing gates 29 and
223 takes 2,066,951,276 of those into the remaining tests. Each
chunk's two CRT traversal orders agree on its full terminal list.
Four short original sample intervals, including both tail and
full-piece boundaries, match the old census. The resulting
terminal count and complete old indices are sealed before any
stock test. The short checker uses those same physical indices
to verify every remaining original mask and to reconstruct all
eight actual block-31 products independently.

For the grouped join, fix a left residue a, let s be its
right-wheel shift, and let W be either zero or one right-wheel
period. A scaled right residue v gives the index
i = a + m(v + W - s). An allowed index class t modulo 29*223
therefore selects a single bin
v = (t - a)/m + s - W modulo 29*223.
The exact CRT inverse exists because both gates are outside
the base wheels. Each bin is sorted, so two binary searches
isolate the required interval. The original live endpoints,
signed phases and stock orientations are unchanged.

## Short readback from the sealed handoff

Run these from this directory with the original native inputs.

```sh
sha256sum -c SHA256SUMS
python3 -B verify_17_17.py --inputs /path/to/native-inputs
python3 -B settle_17_17.py --inputs /path/to/native-inputs --prior-3144 /path/to/3144 --product-only --verify-dir .
python3 -B close_pair.py --inputs /path/to/native-inputs --last-sha256 5964a90486db72219609b7e45a492df9f06b043388700b7df736f3495baf75a9 > receipt.readback.json
cmp receipt.readback.json receipt.json
```

The first key's handoff is `count_17_17.json` and
`indices_17_17.json`. For the final key it is
`scope_1_1.json`, `join_29_223_1_1.json`, and
`terminal_checkpoint_1_1.json`. The checkpoint has the ordered
per-band vectors and all exact partition receipts. The two
individual stock receipts are `receipt_17_17.json` and
`receipt_1_1.json`. Only the combined receipt claims closure
of both keys.

## Full reconstruction

The previous native and frozen package paths are kept as siblings.
The (17,17) census uses the prior #3144 census and all the historical
arguments documented by #3144. It skips stock tests and regenerates
the sealed handoff. The combined (1,1) terminal replay uses the
actual predecessor's previously compiled census for short controls.

```sh
g++ -std=c++20 -O3 -Wall -Wextra prefix_join.cpp -o prefix_join
g++ -std=c++20 -O3 -Wall -Wextra terminal_join.cpp -o terminal_join
python3 -B scope_1_1.py --inputs /path/to/native-inputs > scope_1_1.readback.json
cmp scope_1_1.readback.json scope_1_1.json
python3 -B prefix_1_1.py --inputs /path/to/native-inputs --group 29-223 --old-census /path/to/3144/census > join.readback.json
cmp join.readback.json join_29_223_1_1.json
python3 -B finish_1_1.py --inputs /path/to/native-inputs --prior-3144 /path/to/3144 > receipt_1_1.readback.json
cmp receipt_1_1.readback.json receipt_1_1.json
```

The (17,17) count took 222.8 seconds. The reduced (1,1) terminal
count and scalar/product calculation took 72.8 seconds locally.
The first (1,1) terminal attempt stopped before stock tests on a
missing import in receipt assembly. The repaired run repeated
the terminal calculation with a durable exact checkpoint.
