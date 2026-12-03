# Q6c original f36 signed-window transfer

This increment checks the original f36 control of [#3337 at head
8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a](https://raw.githubusercontent.com/Samsen879/a303656/8fcbe8146302cfdbd4dc849e9e5ee168fe914e4a/analysis/q6c-native-divisor-circle-stock-inverse/SHA256SUMS.txt).
Use the compact source files from [#3353](https://github.com/Samsen879/a303656/pull/3353) as the pinned f34 dependency. Both sets of integer data are rebuilt from the original archive and hash-pinned; neither generated file is committed.

## Arithmetic checked

The native allocation is d = 3^4701 G e and t = 3^17909 F k, where
G is reduced f36, F is f34, e = 26226987237313, and e*k = N.
Lean checks both exact exponents, dt = S, the two stock gcds, the fixed
t cut, the literal inverse of T modulo H², and the original lower and
upper brackets for V.

Let c = 3^4701, P = H², w = T/c, and z0 = V/c. The reusable ternary
proof shows every raw point satisfying the depth-4702 signed gate is
a multiple of c. After division its remaining constraint is a single
digit modulo 3. Since c is a unit modulo P, a verified stock class pulls
back exactly. The new endpoints are ceil(V0/c) and floor(V1/c), with
both adjacent failures checked. The original physical inequalities
are equivalent to membership in that closed reduced window.

At the archive's f36 control, w ≡ 2 and z0 ≡ 1 modulo 3. Thus the strong
minus sign uses z+w, and the weak factor V−T has exact depth 4701.
The three reduced classes have period 3P.

| Stock order | Strong sign | Canonical representative | Reduced lifts |
|---|---|---|---|
| G, F | Minus | z0 | [z0] |
| G, F | Plus | z0+P | empty |
| F, G | Plus | 3P−z0 | empty |

The raw swapped stock root P−V lies above the window and fails divisibility
by 3. In particular, it cannot be divided by c as an integer. Its exact
stock class nevertheless has the distinct reduced representative P−z0
before the one-digit condition is added.

The two original radicands are both 8 modulo 37. Lean proves that neither
can be an integer square, so the control remains excluded as a full witness.

## Authentication and replay

The Python exporter reads three hash-pinned fields from the original
`D13_fixed_U_mixed_q_order_caps.zip` (SHA-256
`0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957`).
It rebuilds the common receiver and both raw endpoint pairs, compares
them with the prior certificate, and checks the individual archived f36
V digest `6cd3dc2bdbd26f8b09cb8762c179f3125f7718b293a1f463da1493ad8762b5d1`.
It then emits four hexadecimal constants. Source extraction and digest
verification are external to Lean. Lean checks arithmetic on those exact
literals, including the computed reduced lift classes.

With Lean 4.28.0 on PATH, run

```sh
sh replay.sh /path/to/lean-q6c-native-f34-signed-control /path/to/D13_fixed_U_mixed_q_order_caps.zip
```

Both paths are required.
The replay verifies hashes, works in a fresh temporary directory, and
audits 23 new declarations.
