# Finite progression products by index residue

Let n be the length and w > 0 the residue width. Write n = wq + t with
0 ≤ t < w. For each 0 ≤ r < w, the class consists of r + wj for
0 ≤ j < q + [r < t]. The code proves both directions of this clipping
rule, unique coordinates, the first excluded index, and a converse for
a submitted class length.

For a progression with start a and step d, the class progression has
start a + dr and step dw. The complete product modulo m equals the
product modulo m of the individually reduced class products. The
formal identity requires no coprimality. The source uses Lean's integer
remainder, which is the usual canonical residue when m > 0.

For a = -2, d = 3, n = 5 and w = 2, the classes contain (-2, 4, 10)
and (1, 7). Modulo 11 their products are 8 and 7, and the combined
residue is 1. An omitted-endpoint control uses a = 2, d = 3, n = 5 and
w = 2 modulo 7. Truncating both classes to length 2 drops the factor 14.
The full product gives residue 0, while the truncated result gives 5.
Only the truncated result appears to be a unit modulo 7.

[The D13-specific certificate](https://github.com/Samsen879/a303656/pull/2957) already used residue retiling for an authenticated progression. This file isolates the generic integer identity and checks exact coverage in both directions, separately from any stock, input archive or evaluator.

## Replay

Run from this directory with Lean 4.28.0 available.

~~~sh
sha256sum -c SHA256SUMS.txt
set -euo pipefail
lean --version
lean ProgressionRetile.lean | cmp ROOT_REPLAY.txt -
~~~

The source imports only Std. The declaration audit is printed by Lean.
