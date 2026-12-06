# R7-06 — two-sevenths finite-window certificate

For every real \(X\ge 2^{(2/7)2^{77}}\), the assembled bound for the A303656
exceptional proportion in \((X,2X]\) is strictly below
\(224201500994324/10^{18}\) (224.201500994324 ppm), with the denominator
\(\lfloor2X\rfloor-\lfloor X\rfloor\). The exceptional set consists of the
positive integers that have no representation \(a^2+b^2+3^u+5^v\) with
\(a,b,u,v\) nonnegative integers.

[INPUTS.md](INPUTS.md) states the proof interface and the all-real-window
assembly. [PINS.json](PINS.json) identifies the public inputs by commit, path
and Git blob. The raw Gaussian endpoint inequality is taken directly from
[#3395](https://github.com/Samsen879/a303656/blob/85326a30f1182ce91429689b61cb1697537bb9b2/analysis/r7-06-complete-gauss-endpoint-transport/PROOF.md).
The global window conclusion uses that theorem together with the inherited
head, weighted AP, signed-band and complete mixed-tail inputs. It makes no
claim about an optimal onset or a pointwise representation theorem.

From the extracted directory, run:

```sh
python3 -I -B replay.py
```

The offline receipt regenerates the 7,200 mark fibres, both raw and signed
mark constants, complete-tail input and one upward-directed seven-term
ledger. The scaler is the byte-pinned Wave 292 max-slope implementation with
an exact local adapter. The other directed implementation is outside this
package. The receipt checks numerical hypotheses and arithmetic at the
single fixed \(Z,H_3,H_5\) tuple. The proof in INPUTS.md and its pinned
antecedents supply the quantified estimates for larger real \(X\).

The displayed upward entries are
\(17390,\ 1280940,\ 1,\ 67789,\ 46140,\ 6303606,\ 1\).
The ceiling of the unrounded sum is \(7715864\), separately from the
two reserve ticks. The table compares exact rational onsets and caps.

| Certificate | \(\log_2\) of onset | Strict cap numerator at denominator \(10^{18}\) |
|---|---:|---:|
| #3308 old incumbent at the new onset, #3291 \(s=75\) | \(2^{75}\) | 224201506259076 |
| This receipt | \(2^{78}/7\) | 224201500994324 |
| #3308, #3291 \(s=76\) | \(2^{76}\) | 224201503079521 |
| #3286 \(s=77\) | \(2^{77}\) | 224201501004809 |

The \(2/7\) point gives a smaller cap 5,264,752 ticks below the old
incumbent at its own onset. It dominates the \(s=76,77\) points. The
earlier \(s=75\) point remains incomparable. The save against #3286
is 10,485 ticks. These comparisons concern the explicit global
finite-window frontier.

Use **--exact** to emit the seven full rational charges as compact JSON.
**--public-receipts HEAD3286 FRONTIER3308** additionally authenticates the
original public receipt bytes and the exact Pareto rows; supply the two
files labelled "#3286 receipt" and "#3308 receipt" in PINS.json. The
default offline run uses the three explicitly listed rows.
