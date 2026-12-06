# Exact dyadic shells for canonical two-square pairs

This Lean 4.28.0 Std bundle formalizes the finite halving argument in
[pinned #2790](https://raw.githubusercontent.com/Samsen879/a303656/910235b00ee22e5b9322266679ee0b4531e167ae/analysis/individual-ordinary-norm-mod60/PROOF.md#L52).
Three verbatim modules reuse canonical doubling, halving, label slots,
and the odd-norm congruence from [pinned #2782](https://raw.githubusercontent.com/Samsen879/a303656/658a46cb3dcfbd1e6f7d36dd34559fc79d8c1724/analysis/lean-odd-gap-doubling-physical-bridge/SHA256SUMS).

Write $t$ for the larger shift, $h$ for the nonnegative gap, and $k=n-t$
for the nonnegative offset. A valid ordered occurrence has canonical norm
pair $(k+h,k)$ and retains both original witness slots.

When $4\mid h$, both norms have the same uniquely determined residue
$k\bmod4$. Lean verifies disjointness and the finite count identities.
Shell 3 is empty since an odd two-square norm is $1\bmod4$. Shell 1 is
the total count minus the even count, and shell 2 is the even count minus
shell 0. Additionally, if $h\equiv4\pmod8$, shell 2 is empty. Halving
a norm that is $2\bmod4$ gives an odd norm, so the original norm must be
$2\bmod8$.

For every $e\ge0$, the iterated canonical maps are inverse between
norm fibers at $k$ and $2^e k$. They give an occurrence bijection from
gap $g$ to gap $2^e g$ on the portion with offset divisible by $2^e$.
Both original label slots and the zero representation are preserved.
For $e=2$, the map is exactly two applications of canonical doubling
to both witnesses, and acts by $(a,b)\mapsto(2a,2b)$ on each pair.

The physical cut $(L,U]$ reindexes under $n=t+2^e k$ to
$$
\left(\left\lfloor\frac{L-t}{2^e}\right\rfloor,
      \left\lfloor\frac{U-t}{2^e}\right\rfloor\right].
$$
Lean uses positive-denominator integer floor division, including for
negative translated endpoints. Offset zero belongs exactly when
$L<t\le U$. Scaling also preserves equality of translated residues
modulo 15 when both residues are multiplied by $2^e$.

## Native controls

| Labels | Shifts | Integer cut | Counts ordered by offset modulo 4 |
| --- | --- | --- | --- |
| (1,0), (1,1) | 4, 8 | (6,43] | (4,6,0,0) |
| (0,0), (2,0) | 2, 10 | (8,45] | (3,6,4,0) |

The cuts have the same integer points as the fractional cuts in the
[pinned #2790 replay](https://raw.githubusercontent.com/Samsen879/a303656/910235b00ee22e5b9322266679ee0b4531e167ae/analysis/individual-ordinary-norm-mod60/ROOT_REPLAY.txt).
Both reindex to $(-1,8]$ for shell 0. The enumerations are exhaustive
and free of duplicates. At $t=8$, the cut $(7,8]$ reindexes to $(-1,0]$
and contains the zero atom. The cut $(8,9]$ reindexes to $(0,0]$ for shell
0, and its only occurrence has offset 1. This checks the need for floor
division, a strict lower endpoint, and an inclusive upper endpoint.

## Replay

Use `./replay.sh` with the included Elan pin, or pass the Lean binary.

```sh
LEAN=/tmp/h91-norm-lean.IDANvPff/lean-4.28.0-linux/bin/lean ./replay.sh
```

The script checks both hash manifests, rebuilds the modules from scratch,
audits 49 declarations, and checks the executable controls. The scope
is the exact finite shell decomposition and the corresponding bijections.
